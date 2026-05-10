#!/bin/bash

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

# Function to run a script
run_script() {
    local script_path=$1
    echo "Running $script_path"
    python3 "$script_path"
    if [ $? -ne 0 ]; then
        echo "Failed to run $script_path"
        exit 1
    else
        echo "Successfully ran $script_path"
    fi
}
   
# List of scripts to run
scripts=(
    "$SCRIPT_DIR/img.py"
    "$SCRIPT_DIR/audio.py"
    "$SCRIPT_DIR/docs.py"
    "$SCRIPT_DIR/other.py"
    "$SCRIPT_DIR/vids.py"
)


# Run each script in the list
for script in "${scripts[@]}"; do
    run_script "$script"
done
