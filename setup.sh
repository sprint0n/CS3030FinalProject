#!/usr/bin/env bash
# setup.sh orchestrates environment creation, dependency installation, and launches the automation script.
source /home/spencerzundel/miniconda3/etc/profile.d/conda.sh
echo "Running script to search directory for duplicate files, list space taken up by duplicate files, and move duplicate files into output/duplicate_files"

ENVIRONEMENT_NAME='3030_final'
PYTHON_VERSION='3.11'
REQ_FILE='requirements.txt'
OUTPUT_DIR='output'

if conda env list | grep -q "${ENVIRONEMENT_NAME}"; then
    echo "Activating existing environment ${ENVIRONEMENT_NAME}"
    conda activate "${ENVIRONEMENT_NAME}"
else
    echo "Creating and activating environment ${ENVIRONEMENT_NAME}"
    echo "y" | conda create -n "${ENVIRONEMENT_NAME}" python="${PYTHON_VERSION}"
    conda activate "${ENVIRONEMENT_NAME}"
fi
echo "Installing Requirements..."
if [ -f "$REQ_FILE" ]; then
    pip install -r "$REQ_FILE"
    echo "Dependencies installed from ${REQ_FILE}"
else
    echo "    ${REQ_FILE} not found. Skipping dependency install..."
fi
echo "Creating output Directory..."
if [ -d "$OUTPUT_DIR" ]; then
    echo "    Directory already created"
else
    mkdir "${OUTPUT_DIR}"
fi


python3 src/automation.py > output/output.txt
