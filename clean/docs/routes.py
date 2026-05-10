from flask import Blueprint, request, jsonify, current_app
from flask_jwt_extended import jwt_required, get_jwt_identity
from db.models import db, Asset, BusinessVertical, AssetType, ScriptMetadata, AssetUsageLog, SearchIndex
from utils.import_export import import_assets_from_csv, export_assets_to_csv, import_assets_from_json, export_assets_to_json, import_from_zip, export_to_zip
import json
import os
from datetime import datetime
from werkzeug.utils import secure_filename

api_bp = Blueprint('api_bp', __name__)

# Asset endpoints
@api_bp.route('/assets', methods=['GET'])
@jwt_required()
def get_assets():
    try:
        # Get query parameters for filtering and pagination
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        search_query = request.args.get('search', '')
        business_vertical_id = request.args.get('business_vertical_id', type=int)
        asset_type_id = request.args.get('asset_type_id', type=int)
        sort_by = request.args.get('sort_by', 'business_value_score')
        sort_order = request.args.get('sort_order', 'desc')
        
        # Build query
        query = Asset.query.filter(Asset.is_active == True)
        
        # Apply filters
        if business_vertical_id:
            query = query.filter(Asset.business_vertical_id == business_vertical_id)
        
        if asset_type_id:
            query = query.filter(Asset.asset_type_id == asset_type_id)
        
        # Apply search if provided
        if search_query:
            # Search in the search index table
            search_results = db.session.query(SearchIndex, Asset).join(Asset).filter(
                SearchIndex.searchable_content.contains(search_query)
            ).all()
            
            # Extract asset IDs from search results
            asset_ids = [result.Asset.id for result in search_results]
            if asset_ids:
                query = query.filter(Asset.id.in_(asset_ids))
            else:
                # If no search results, return empty
                return jsonify({
                    'assets': [],
                    'total': 0,
                    'page': page,
                    'per_page': per_page,
                    'total_pages': 0
                })
        
        # Apply sorting
        if sort_by == 'name':
            if sort_order == 'asc':
                query = query.order_by(Asset.name.asc())
            else:
                query = query.order_by(Asset.name.desc())
        elif sort_by == 'created_at':
            if sort_order == 'asc':
                query = query.order_by(Asset.created_at.asc())
            else:
                query = query.order_by(Asset.created_at.desc())
        elif sort_by == 'business_value_score':
            if sort_order == 'asc':
                query = query.order_by(Asset.business_value_score.asc())
            else:
                query = query.order_by(Asset.business_value_score.desc())
        else:
            # Default sorting by business value score descending
            query = query.order_by(Asset.business_value_score.desc())
        
        # Paginate results
        paginated_assets = query.paginate(
            page=page, 
            per_page=per_page, 
            error_out=False
        )
        
        # Convert to dictionary
        assets_data = []
        for asset in paginated_assets.items:
            asset_dict = {
                'id': asset.id,
                'name': asset.name,
                'description': asset.description,
                'file_path': asset.file_path,
                'tags': asset.tags.split(',') if asset.tags else [],
                'created_at': asset.created_at.isoformat(),
                'updated_at': asset.updated_at.isoformat() if asset.updated_at else None,
                'revenue_potential': asset.revenue_potential,
                'impact_score': asset.impact_score,
                'effort_score': asset.effort_score,
                'business_value_score': asset.business_value_score,
                'last_used': asset.last_used.isoformat() if asset.last_used else None,
                'usage_count': asset.usage_count,
                'asset_type': {
                    'id': asset.asset_type.id,
                    'name': asset.asset_type.name
                },
                'business_vertical': {
                    'id': asset.business_vertical.id,
                    'name': asset.business_vertical.name
                }
            }
            
            # Add script metadata if it exists
            if asset.script_metadata:
                asset_dict['script_metadata'] = {
                    'language': asset.script_metadata.language,
                    'dependencies': json.loads(asset.script_metadata.dependencies) if asset.script_metadata.dependencies else [],
                    'entry_point': asset.script_metadata.entry_point,
                    'parameters': json.loads(asset.script_metadata.parameters) if asset.script_metadata.parameters else {}
                }
            
            assets_data.append(asset_dict)
        
        return jsonify({
            'assets': assets_data,
            'total': paginated_assets.total,
            'page': page,
            'per_page': per_page,
            'total_pages': paginated_assets.pages
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/assets', methods=['POST'])
@jwt_required()
def create_asset():
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['name', 'asset_type_id', 'business_vertical_id']
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'{field} is required'}), 400
        
        # Create new asset
        asset = Asset(
            name=data['name'],
            description=data.get('description', ''),
            file_path=data.get('file_path', ''),
            asset_type_id=data['asset_type_id'],
            business_vertical_id=data['business_vertical_id'],
            tags=','.join(data.get('tags', [])),
            revenue_potential=data.get('revenue_potential', 0.0),
            impact_score=data.get('impact_score', 0.0),
            effort_score=data.get('effort_score', 0.0),
            business_value_score=data.get('business_value_score', 0.0)
        )
        
        db.session.add(asset)
        db.session.flush()  # Get the ID before committing
        
        # Create/update search index
        search_index = SearchIndex.update_search_index(asset)
        db.session.add(search_index)
        
        # If it's a script, add script metadata
        if data.get('asset_type_id') == 1 and 'script_metadata' in data:  # Assuming script type ID is 1
            script_meta = data['script_metadata']
            script_metadata = ScriptMetadata(
                asset_id=asset.id,
                language=script_meta.get('language', 'Python'),
                dependencies=json.dumps(script_meta.get('dependencies', [])),
                entry_point=script_meta.get('entry_point', ''),
                parameters=json.dumps(script_meta.get('parameters', {}))
            )
            db.session.add(script_metadata)
        
        db.session.commit()
        
        return jsonify({
            'message': 'Asset created successfully',
            'asset_id': asset.id
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@api_bp.route('/assets/<int:asset_id>', methods=['GET'])
@jwt_required()
def get_asset(asset_id):
    try:
        asset = Asset.query.get_or_404(asset_id)
        
        # Log the asset access
        current_user_id = get_jwt_identity()
        log_entry = AssetUsageLog(
            asset_id=asset_id,
            user_id=current_user_id,
            action='view'
        )
        db.session.add(log_entry)
        
        # Update usage count and last used
        asset.usage_count += 1
        asset.last_used = datetime.utcnow()
        db.session.commit()
        
        asset_dict = {
            'id': asset.id,
            'name': asset.name,
            'description': asset.description,
            'file_path': asset.file_path,
            'tags': asset.tags.split(',') if asset.tags else [],
            'created_at': asset.created_at.isoformat(),
            'updated_at': asset.updated_at.isoformat() if asset.updated_at else None,
            'revenue_potential': asset.revenue_potential,
            'impact_score': asset.impact_score,
            'effort_score': asset.effort_score,
            'business_value_score': asset.business_value_score,
            'last_used': asset.last_used.isoformat() if asset.last_used else None,
            'usage_count': asset.usage_count,
            'asset_type': {
                'id': asset.asset_type.id,
                'name': asset.asset_type.name
            },
            'business_vertical': {
                'id': asset.business_vertical.id,
                'name': asset.business_vertical.name
            }
        }
        
        # Add script metadata if it exists
        if asset.script_metadata:
            asset_dict['script_metadata'] = {
                'language': asset.script_metadata.language,
                'dependencies': json.loads(asset.script_metadata.dependencies) if asset.script_metadata.dependencies else [],
                'entry_point': asset.script_metadata.entry_point,
                'parameters': json.loads(asset.script_metadata.parameters) if asset.script_metadata.parameters else {}
            }
        
        return jsonify(asset_dict)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/assets/<int:asset_id>', methods=['PUT'])
@jwt_required()
def update_asset(asset_id):
    try:
        asset = Asset.query.get_or_404(asset_id)
        data = request.get_json()
        
        # Update asset fields
        if 'name' in data:
            asset.name = data['name']
        if 'description' in data:
            asset.description = data['description']
        if 'file_path' in data:
            asset.file_path = data['file_path']
        if 'tags' in data:
            asset.tags = ','.join(data['tags']) if isinstance(data['tags'], list) else data['tags']
        if 'revenue_potential' in data:
            asset.revenue_potential = data['revenue_potential']
        if 'impact_score' in data:
            asset.impact_score = data['impact_score']
        if 'effort_score' in data:
            asset.effort_score = data['effort_score']
        if 'business_value_score' in data:
            asset.business_value_score = data['business_value_score']
        
        # Update search index
        search_index = SearchIndex.update_search_index(asset)
        db.session.add(search_index)
        
        # Handle script metadata if present
        if 'script_metadata' in data:
            script_meta = data['script_metadata']
            script_metadata = ScriptMetadata.query.filter_by(asset_id=asset_id).first()
            
            if script_metadata:
                # Update existing
                script_metadata.language = script_meta.get('language', script_metadata.language)
                script_metadata.dependencies = json.dumps(script_meta.get('dependencies', []))
                script_metadata.entry_point = script_meta.get('entry_point', script_metadata.entry_point)
                script_metadata.parameters = json.dumps(script_meta.get('parameters', {}))
            else:
                # Create new
                script_metadata = ScriptMetadata(
                    asset_id=asset_id,
                    language=script_meta.get('language', 'Python'),
                    dependencies=json.dumps(script_meta.get('dependencies', [])),
                    entry_point=script_meta.get('entry_point', ''),
                    parameters=json.dumps(script_meta.get('parameters', {}))
                )
                db.session.add(script_metadata)
        
        asset.updated_at = datetime.utcnow()
        db.session.commit()
        
        return jsonify({'message': 'Asset updated successfully'})
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@api_bp.route('/assets/<int:asset_id>', methods=['DELETE'])
@jwt_required()
def delete_asset(asset_id):
    try:
        asset = Asset.query.get_or_404(asset_id)
        asset.is_active = False  # Soft delete
        db.session.commit()
        
        return jsonify({'message': 'Asset deleted successfully'})
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

# Import/Export endpoints
@api_bp.route('/assets/import/csv', methods=['POST'])
@jwt_required()
def import_assets_csv():
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400

        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400

        if not file.filename.endswith('.csv'):
            return jsonify({'error': 'Only CSV files are allowed'}), 400

        # Save uploaded file temporarily
        filename = secure_filename(file.filename)
        temp_path = os.path.join('/tmp', filename)
        file.save(temp_path)

        # Import assets
        result = import_assets_from_csv(temp_path, db.session)

        # Clean up temp file
        os.remove(temp_path)

        if result['success']:
            return jsonify(result), 200
        else:
            return jsonify(result), 400

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/assets/import/json', methods=['POST'])
@jwt_required()
def import_assets_json():
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400

        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400

        if not file.filename.endswith('.json'):
            return jsonify({'error': 'Only JSON files are allowed'}), 400

        # Save uploaded file temporarily
        filename = secure_filename(file.filename)
        temp_path = os.path.join('/tmp', filename)
        file.save(temp_path)

        # Import assets
        result = import_assets_from_json(temp_path, db.session)

        # Clean up temp file
        os.remove(temp_path)

        if result['success']:
            return jsonify(result), 200
        else:
            return jsonify(result), 400

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/assets/import/zip', methods=['POST'])
@jwt_required()
def import_assets_zip():
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400

        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400

        if not file.filename.endswith('.zip'):
            return jsonify({'error': 'Only ZIP files are allowed'}), 400

        # Save uploaded file temporarily
        filename = secure_filename(file.filename)
        temp_path = os.path.join('/tmp', filename)
        file.save(temp_path)

        # Import assets
        assets_dir = current_app.config.get('ASSETS_DIR', './assets')
        result = import_from_zip(temp_path, db.session, assets_dir)

        # Clean up temp file
        os.remove(temp_path)

        if result['success']:
            return jsonify(result), 200
        else:
            return jsonify(result), 400

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/assets/export/csv', methods=['POST'])
@jwt_required()
def export_assets_csv():
    try:
        data = request.get_json()
        asset_ids = data.get('asset_ids', [])

        if not asset_ids:
            return jsonify({'error': 'No asset IDs provided'}), 400

        # Export assets
        file_path = export_assets_to_csv(asset_ids, db.session)

        # Return file path for download
        return jsonify({
            'file_path': file_path,
            'message': 'Export completed successfully'
        }), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/assets/export/json', methods=['POST'])
@jwt_required()
def export_assets_json():
    try:
        data = request.get_json()
        asset_ids = data.get('asset_ids', [])

        if not asset_ids:
            return jsonify({'error': 'No asset IDs provided'}), 400

        # Export assets
        file_path = export_assets_to_json(asset_ids, db.session)

        # Return file path for download
        return jsonify({
            'file_path': file_path,
            'message': 'Export completed successfully'
        }), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/assets/export/zip', methods=['POST'])
@jwt_required()
def export_assets_zip():
    try:
        data = request.get_json()
        asset_ids = data.get('asset_ids', [])

        if not asset_ids:
            return jsonify({'error': 'No asset IDs provided'}), 400

        # Export assets
        assets_dir = current_app.config.get('ASSETS_DIR', './assets')
        file_path = export_to_zip(asset_ids, db.session, assets_dir)

        # Return file path for download
        return jsonify({
            'file_path': file_path,
            'message': 'Export completed successfully'
        }), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Business Verticals endpoints
@api_bp.route('/business-verticals', methods=['GET'])
@jwt_required()
def get_business_verticals():
    try:
        verticals = BusinessVertical.query.all()
        verticals_data = [{
            'id': v.id,
            'name': v.name,
            'description': v.description,
            'created_at': v.created_at.isoformat()
        } for v in verticals]

        return jsonify(verticals_data)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Asset Types endpoints
@api_bp.route('/asset-types', methods=['GET'])
@jwt_required()
def get_asset_types():
    try:
        types = AssetType.query.all()
        types_data = [{
            'id': t.id,
            'name': t.name,
            'description': t.description
        } for t in types]
        
        return jsonify(types_data)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Search endpoint
@api_bp.route('/search', methods=['GET'])
@jwt_required()
def search_assets():
    try:
        query = request.args.get('q', '')
        if not query:
            return jsonify({'error': 'Search query is required'}), 400
        
        # Search in the search index table
        search_results = db.session.query(SearchIndex, Asset).join(Asset).filter(
            SearchIndex.searchable_content.contains(query)
        ).all()
        
        results = []
        for search_idx, asset in search_results:
            result = {
                'id': asset.id,
                'name': asset.name,
                'description': asset.description,
                'business_value_score': asset.business_value_score,
                'match_snippet': search_idx.searchable_content[:200] + '...' if len(search_idx.searchable_content) > 200 else search_idx.searchable_content
            }
            results.append(result)
        
        return jsonify(results)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Stats endpoint
@api_bp.route('/stats', methods=['GET'])
@jwt_required()
def get_stats():
    try:
        total_assets = Asset.query.count()
        active_assets = Asset.query.filter(Asset.is_active == True).count()
        total_scripts = Asset.query.join(AssetType).filter(AssetType.name == 'Script').count()
        total_datasets = Asset.query.join(AssetType).filter(AssetType.name == 'Dataset').count()
        
        # Top business verticals by asset count
        top_verticals = db.session.query(
            BusinessVertical.name, 
            db.func.count(Asset.id).label('count')
        ).join(Asset).group_by(BusinessVertical.id).order_by(db.func.count(Asset.id).desc()).limit(5).all()
        
        stats = {
            'total_assets': total_assets,
            'active_assets': active_assets,
            'total_scripts': total_scripts,
            'total_datasets': total_datasets,
            'top_business_verticals': [{'name': v[0], 'count': v[1]} for v in top_verticals]
        }
        
        return jsonify(stats)
    except Exception as e:
        return jsonify({'error': str(e)}), 500