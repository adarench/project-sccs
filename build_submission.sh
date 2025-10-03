#!/bin/bash
# Build script for SCC project submission

echo "Cleaning up cache files..."
find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null
find . -type f -name "*.pyc" -delete 2>/dev/null
find . -type d -name ".pytest_cache" -exec rm -rf {} + 2>/dev/null

echo "Creating submission zip..."
cd ..
rm -f adarench-scc-project.zip
zip -r adarench-scc-project.zip project-scc \
    -x "project-scc/.git/*" \
    -x "project-scc/__pycache__/*" \
    -x "project-scc/.pytest_cache/*" \
    -x "project-scc/*.pyc" \
    -x "project-scc/soc-Slashdot0902.txt.gz" \
    -x "project-scc/slashdot_edges.txt" \
    -x "project-scc/.DS_Store" \
    -x "project-scc/*/.DS_Store" \
    -x "project-scc/test_scc*.py" \
    -x "project-scc/test_scc*.html"

echo "Done! Created adarench-scc-project.zip"
ls -lh adarench-scc-project.zip
