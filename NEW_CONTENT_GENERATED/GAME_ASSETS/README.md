# Game Asset Tools Package

## 📦 What's Included

Professional tools for generating and managing game assets.

### Tools Included:

1. **asset_generator.py** - Procedural game asset generation
   - Textures (noise, gradient, checker, wood)
   - Tilemaps
   - Sprite sheets

2. **asset_manager.py** - Asset library management
   - Directory scanning
   - Duplicate detection
   - Size optimization

## 🚀 Quick Start

```bash
# Generate assets
python asset_generator.py --type texture --style wood --output wood.json
python asset_generator.py --type tilemap --width 32 --height 32

# Manage assets
python asset_manager.py scan /path/to/assets
python asset_manager.py duplicates /path/to/assets
```

## 💼 Licensing

Personal and commercial use allowed. Cannot resell tools as-is.
