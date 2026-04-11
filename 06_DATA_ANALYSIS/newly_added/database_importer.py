"""
Database importer module for automation ecosystem database consolidation system
Builds database import scripts
"""

import psycopg2
import json
from typing import List, Dict
from datetime import datetime
import config


class DatabaseImporter:
    def __init__(self):
        self.connection_params = config.DATABASE_CONFIG
    
    def connect_to_database(self):
        """
        Creates a connection to the PostgreSQL database
        """
        try:
            conn = psycopg2.connect(
                host=self.connection_params['host'],
                port=self.connection_params['port'],
                database=self.connection_params['database'],
                user=self.connection_params['username'],
                password=self.connection_params['password']
            )
            return conn
        except psycopg2.Error as e:
            print(f"Error connecting to database: {e}")
            return None
    
    def setup_database_schema(self, conn):
        """
        Sets up the database schema by executing CREATE TABLE statements
        """
        from sql_generators.sql_generator import SQLGenerator
        sql_gen = SQLGenerator()
        
        create_sql = sql_gen.generate_create_tables_sql()
        
        try:
            with conn.cursor() as cursor:
                cursor.execute(create_sql)
                conn.commit()
                print("Database schema created successfully")
        except psycopg2.Error as e:
            print(f"Error creating database schema: {e}")
            conn.rollback()
    
    def import_assets(self, conn, assets: List[Dict]):
        """
        Imports assets into the database
        """
        try:
            with conn.cursor() as cursor:
                for asset in assets:
                    # Prepare values
                    file_path = asset['file_path']
                    file_name = asset['file_name']
                    file_size = asset['file_size']
                    file_extension = asset['file_extension']
                    mime_type = asset.get('mime_type', '')
                    modified_time = asset['modified_time']
                    created_time = asset.get('created_time', datetime.now())
                    category = asset.get('category', '')
                    refined_category = asset.get('refined_category', '')
                    primary_category = asset.get('primary_category', '')
                    sub_category = asset.get('sub_category', '')
                    business_vertical = asset.get('business_vertical', '')
                    tech_stack = asset.get('tech_stack', [])
                    file_hash = asset.get('file_hash', '')
                    relative_path = asset.get('relative_path', '')
                    is_excluded = asset.get('is_excluded', False)
                    is_priority = asset.get('is_priority', False)
                    business_value_score = asset.get('business_value_score', 0)
                    business_value_tier = asset.get('business_value_tier', '')
                    
                    # Convert tech_stack to PostgreSQL array format
                    tech_stack_str = '{' + ','.join([f'"{tech}"' for tech in tech_stack]) + '}'
                    
                    # Execute INSERT with ON CONFLICT
                    insert_query = """
                    INSERT INTO assets (
                        file_path, file_name, file_size, file_extension, mime_type, 
                        modified_time, created_time, category, refined_category, 
                        primary_category, sub_category, business_vertical, 
                        tech_stack, file_hash, relative_path, is_excluded, 
                        is_priority, business_value_score, business_value_tier
                    ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                    ON CONFLICT (file_path) DO UPDATE SET
                        file_name = EXCLUDED.file_name,
                        file_size = EXCLUDED.file_size,
                        file_extension = EXCLUDED.file_extension,
                        mime_type = EXCLUDED.mime_type,
                        modified_time = EXCLUDED.modified_time,
                        created_time = EXCLUDED.created_time,
                        category = EXCLUDED.category,
                        refined_category = EXCLUDED.refined_category,
                        primary_category = EXCLUDED.primary_category,
                        sub_category = EXCLUDED.sub_category,
                        business_vertical = EXCLUDED.business_vertical,
                        tech_stack = EXCLUDED.tech_stack,
                        file_hash = EXCLUDED.file_hash,
                        relative_path = EXCLUDED.relative_path,
                        is_excluded = EXCLUDED.is_excluded,
                        is_priority = EXCLUDED.is_priority,
                        business_value_score = EXCLUDED.business_value_score,
                        business_value_tier = EXCLUDED.business_value_tier;
                    """
                    
                    cursor.execute(insert_query, (
                        file_path, file_name, file_size, file_extension, mime_type,
                        modified_time, created_time, category, refined_category,
                        primary_category, sub_category, business_vertical,
                        tech_stack_str, file_hash, relative_path,
                        is_excluded, is_priority, business_value_score, business_value_tier
                    ))
                
                conn.commit()
                print(f"Successfully imported {len(assets)} assets into the database")
        except psycopg2.Error as e:
            print(f"Error importing assets: {e}")
            conn.rollback()
    
    def import_duplicates(self, conn, duplicate_results: Dict):
        """
        Imports duplicate detection results into the database
        """
        try:
            with conn.cursor() as cursor:
                group_counter = 1
                for file_hash, files in duplicate_results.get('exact_duplicates', {}).items():
                    for asset in files:
                        file_path = asset['file_path']
                        
                        insert_query = """
                        INSERT INTO duplicates (file_hash, file_path, duplicate_group_id)
                        VALUES (%s, %s, %s)
                        ON CONFLICT (file_path) DO UPDATE SET
                            file_hash = EXCLUDED.file_hash,
                            duplicate_group_id = EXCLUDED.duplicate_group_id;
                        """
                        
                        cursor.execute(insert_query, (file_hash, file_path, group_counter))
                    
                    group_counter += 1
                
                conn.commit()
                print(f"Successfully imported duplicate information into the database")
        except psycopg2.Error as e:
            print(f"Error importing duplicates: {e}")
            conn.rollback()
    
    def import_categories(self, conn, assets: List[Dict]):
        """
        Imports category information into the database
        """
        try:
            with conn.cursor() as cursor:
                # Collect unique categories
                categories = set()
                for asset in assets:
                    categories.add(asset.get('category', 'other'))
                    categories.add(asset.get('refined_category', 'other'))
                    categories.add(asset.get('primary_category', 'other'))
                    categories.add(asset.get('sub_category', 'other'))
                
                for category in categories:
                    insert_query = """
                    INSERT INTO categories (name)
                    VALUES (%s)
                    ON CONFLICT (name) DO NOTHING;
                    """
                    
                    cursor.execute(insert_query, (category,))
                
                conn.commit()
                print(f"Successfully imported {len(categories)} categories into the database")
        except psycopg2.Error as e:
            print(f"Error importing categories: {e}")
            conn.rollback()
    
    def import_business_verticals(self, conn, assets: List[Dict]):
        """
        Imports business vertical information into the database
        """
        try:
            with conn.cursor() as cursor:
                # Collect unique business verticals
                verticals = set(asset.get('business_vertical', 'general') for asset in assets)
                
                for vertical in verticals:
                    insert_query = """
                    INSERT INTO business_verticals (name)
                    VALUES (%s)
                    ON CONFLICT (name) DO NOTHING;
                    """
                    
                    cursor.execute(insert_query, (vertical,))
                
                conn.commit()
                print(f"Successfully imported {len(verticals)} business verticals into the database")
        except psycopg2.Error as e:
            print(f"Error importing business verticals: {e}")
            conn.rollback()
    
    def run_full_import(self, assets: List[Dict], duplicate_results: Dict = None):
        """
        Runs the complete import process
        """
        print("Starting database import process...")
        
        # Connect to database
        conn = self.connect_to_database()
        if not conn:
            print("Failed to connect to database. Import aborted.")
            return False
        
        try:
            # Setup schema
            self.setup_database_schema(conn)
            
            # Import categories and business verticals first (for foreign key references)
            self.import_categories(conn, assets)
            self.import_business_verticals(conn, assets)
            
            # Import assets
            self.import_assets(conn, assets)
            
            # Import duplicates if provided
            if duplicate_results:
                self.import_duplicates(conn, duplicate_results)
            
            print("Database import completed successfully!")
            return True
            
        except Exception as e:
            print(f"Error during import process: {e}")
            conn.rollback()
            return False
        finally:
            conn.close()
    
    def create_import_script(self):
        """
        Creates a standalone import script that can be run independently
        """
        script_content = '''#!/usr/bin/env python3
"""
Standalone database import script for automation ecosystem
Generated automatically by the consolidation system
"""

import psycopg2
import json
import sys
from datetime import datetime


def load_assets_from_json(json_file_path):
    """Load assets from JSON file"""
    with open(json_file_path, 'r') as f:
        data = json.load(f)
        # Return either the assets directly or from an included/excluded structure
        if 'included_assets' in data:
            return data['included_assets']
        else:
            return data


def connect_to_database():
    """Connect to PostgreSQL database"""
    try:
        conn = psycopg2.connect(
            host='localhost',
            port=5432,
            database='automation_ecosystem',
            user='admin',
            password='password'
        )
        return conn
    except psycopg2.Error as e:
        print(f"Error connecting to database: {e}")
        return None


def setup_database_schema(conn):
    """Setup database schema"""
    create_sql = """
CREATE TABLE IF NOT EXISTS assets (
    id SERIAL PRIMARY KEY,
    file_path VARCHAR(1000) NOT NULL UNIQUE,
    file_name VARCHAR(255) NOT NULL,
    file_size BIGINT,
    file_extension VARCHAR(20),
    mime_type VARCHAR(100),
    modified_time TIMESTAMP,
    created_time TIMESTAMP,
    category VARCHAR(50),
    refined_category VARCHAR(50),
    primary_category VARCHAR(50),
    sub_category VARCHAR(50),
    business_vertical VARCHAR(50),
    tech_stack TEXT[],
    file_hash VARCHAR(64),
    relative_path VARCHAR(1000),
    is_excluded BOOLEAN DEFAULT FALSE,
    is_priority BOOLEAN DEFAULT FALSE,
    business_value_score DECIMAL(5,2),
    business_value_tier VARCHAR(50),
    date_added TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS duplicates (
    id SERIAL PRIMARY KEY,
    file_hash VARCHAR(64) NOT NULL,
    file_path VARCHAR(1000) NOT NULL,
    duplicate_group_id INTEGER,
    date_detected TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS categories (
    id SERIAL PRIMARY KEY,
    name VARCHAR(50) UNIQUE NOT NULL,
    description TEXT,
    parent_category_id INTEGER REFERENCES categories(id),
    date_added TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS business_verticals (
    id SERIAL PRIMARY KEY,
    name VARCHAR(50) UNIQUE NOT NULL,
    description TEXT,
    date_added TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_assets_category ON assets(category);
CREATE INDEX IF NOT EXISTS idx_assets_business_vertical ON assets(business_vertical);
CREATE INDEX IF NOT EXISTS idx_assets_business_value_score ON assets(business_value_score);
CREATE INDEX IF NOT EXISTS idx_assets_file_extension ON assets(file_extension);
CREATE INDEX IF NOT EXISTS idx_assets_modified_time ON assets(modified_time);
CREATE INDEX IF NOT EXISTS idx_assets_is_priority ON assets(is_priority);
CREATE INDEX IF NOT EXISTS idx_duplicates_file_hash ON duplicates(file_hash);

-- View for high-value assets
CREATE OR REPLACE VIEW high_value_assets AS
SELECT * FROM assets 
WHERE business_value_score >= 60
ORDER BY business_value_score DESC;

-- View for assets by category
CREATE OR REPLACE VIEW assets_by_category AS
SELECT 
    category,
    COUNT(*) as asset_count,
    SUM(file_size) as total_size,
    AVG(business_value_score) as avg_business_value
FROM assets
GROUP BY category
ORDER BY asset_count DESC;

-- View for assets by business vertical
CREATE OR REPLACE VIEW assets_by_business_vertical AS
SELECT 
    business_vertical,
    COUNT(*) as asset_count,
    SUM(file_size) as total_size,
    AVG(business_value_score) as avg_business_value
FROM assets
GROUP BY business_vertical
ORDER BY asset_count DESC;

-- View for priority assets
CREATE OR REPLACE VIEW priority_assets AS
SELECT * FROM assets 
WHERE is_priority = TRUE
ORDER BY business_value_score DESC;

-- View for potential consolidation targets (duplicates and similar files)
CREATE OR REPLACE VIEW consolidation_targets AS
SELECT DISTINCT a.* 
FROM assets a
JOIN duplicates d ON a.file_path = d.file_path;
"""
    
    try:
        with conn.cursor() as cursor:
            cursor.execute(create_sql)
            conn.commit()
            print("Database schema created successfully")
    except psycopg2.Error as e:
        print(f"Error creating database schema: {e}")
        conn.rollback()


def import_assets(conn, assets):
    """Import assets into the database"""
    try:
        with conn.cursor() as cursor:
            for i, asset in enumerate(assets):
                # Prepare values with defaults
                file_path = asset.get('file_path', '')
                file_name = asset.get('file_name', '')
                file_size = asset.get('file_size', 0)
                file_extension = asset.get('file_extension', '')
                mime_type = asset.get('mime_type', '')
                modified_time = asset.get('modified_time', datetime.now())
                created_time = asset.get('created_time', datetime.now())
                category = asset.get('category', '')
                refined_category = asset.get('refined_category', '')
                primary_category = asset.get('primary_category', '')
                sub_category = asset.get('sub_category', '')
                business_vertical = asset.get('business_vertical', '')
                tech_stack = asset.get('tech_stack', [])
                file_hash = asset.get('file_hash', '')
                relative_path = asset.get('relative_path', '')
                is_excluded = asset.get('is_excluded', False)
                is_priority = asset.get('is_priority', False)
                business_value_score = asset.get('business_value_score', 0)
                business_value_tier = asset.get('business_value_tier', '')
                
                # Convert tech_stack to PostgreSQL array format
                tech_stack_str = '{{{}}}'.format(','.join([f'"{tech}"' for tech in tech_stack]))
                
                # Execute INSERT with ON CONFLICT
                insert_query = """
                INSERT INTO assets (
                    file_path, file_name, file_size, file_extension, mime_type, 
                    modified_time, created_time, category, refined_category, 
                    primary_category, sub_category, business_vertical, 
                    tech_stack, file_hash, relative_path, is_excluded, 
                    is_priority, business_value_score, business_value_tier
                ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (file_path) DO UPDATE SET
                    file_name = EXCLUDED.file_name,
                    file_size = EXCLUDED.file_size,
                    file_extension = EXCLUDED.file_extension,
                    mime_type = EXCLUDED.mime_type,
                    modified_time = EXCLUDED.modified_time,
                    created_time = EXCLUDED.created_time,
                    category = EXCLUDED.category,
                    refined_category = EXCLUDED.refined_category,
                    primary_category = EXCLUDED.primary_category,
                    sub_category = EXCLUDED.sub_category,
                    business_vertical = EXCLUDED.business_vertical,
                    tech_stack = EXCLUDED.tech_stack,
                    file_hash = EXCLUDED.file_hash,
                    relative_path = EXCLUDED.relative_path,
                    is_excluded = EXCLUDED.is_excluded,
                    is_priority = EXCLUDED.is_priority,
                    business_value_score = EXCLUDED.business_value_score,
                    business_value_tier = EXCLUDED.business_value_tier;
                """
                
                cursor.execute(insert_query, (
                    file_path, file_name, file_size, file_extension, mime_type,
                    modified_time, created_time, category, refined_category,
                    primary_category, sub_category, business_vertical,
                    tech_stack_str, file_hash, relative_path,
                    is_excluded, is_priority, business_value_score, business_value_tier
                ))
                
                # Print progress every 100 assets
                if (i + 1) % 100 == 0:
                    print(f"Imported {i + 1} assets...")
            
            conn.commit()
            print(f"Successfully imported {len(assets)} assets into the database")
    except psycopg2.Error as e:
        print(f"Error importing assets: {e}")
        conn.rollback()


def main():
    if len(sys.argv) != 2:
        print("Usage: python import_script.py <assets_json_file>")
        sys.exit(1)
    
    json_file_path = sys.argv[1]
    
    print("Loading assets from JSON file...")
    assets = load_assets_from_json(json_file_path)
    print(f"Loaded {len(assets)} assets")
    
    print("Connecting to database...")
    conn = connect_to_database()
    if not conn:
        print("Failed to connect to database. Import aborted.")
        sys.exit(1)
    
    try:
        print("Setting up database schema...")
        setup_database_schema(conn)
        
        print("Importing assets...")
        import_assets(conn, assets)
        
        print("Database import completed successfully!")
        
    except Exception as e:
        print(f"Error during import process: {e}")
        conn.rollback()
        sys.exit(1)
    finally:
        conn.close()


if __name__ == "__main__":
    main()
'''
        
        filepath = '/Users/steven/automation_ecosystem_db_consolidation/importers/import_script.py'
        with open(filepath, 'w') as f:
            f.write(script_content)
        
        # Make the script executable
        import os
        os.chmod(filepath, 0o755)
        
        print(f"Standalone import script created at: {filepath}")
        return filepath


def main():
    """
    Main function to test the database importer
    """
    print("Testing database importer...")
    
    # Create the standalone import script
    importer = DatabaseImporter()
    script_path = importer.create_import_script()
    
    print(f"Created import script at: {script_path}")
    print("To use the import script:")
    print(f"  python {script_path} /path/to/assets.json")


if __name__ == "__main__":
    main()