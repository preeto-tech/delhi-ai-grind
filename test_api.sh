#!/bin/bash

# Test script for the API

echo "🧪 Testing Manim Video Generation API..."
echo ""

API_URL="http://localhost:5000"

# Colors
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m'

# Test 1: Health check
echo "Test 1: Health Check"
HEALTH=$(curl -s "$API_URL/health")
if echo "$HEALTH" | grep -q "healthy"; then
    echo -e "${GREEN}✓ Health check passed${NC}"
else
    echo -e "${RED}✗ Health check failed${NC}"
    echo "$HEALTH"
    exit 1
fi
echo ""

# Test 2: Generate video
echo "Test 2: Generate Video"
PROMPT="Create a simple animation explaining the Pythagorean theorem with a right triangle, showing a² + b² = c²"

RESPONSE=$(curl -s -X POST "$API_URL/api/v1/generate" \
    -H "Content-Type: application/json" \
    -d "{
        \"prompt\": \"$PROMPT\",
        \"enable_audio\": true,
        \"review_cycles\": 3
    }")

JOB_ID=$(echo "$RESPONSE" | python3 -c "import sys, json; print(json.load(sys.stdin).get('job_id', ''))")

if [ -z "$JOB_ID" ]; then
    echo -e "${RED}✗ Failed to create job${NC}"
    echo "$RESPONSE"
    exit 1
fi

echo -e "${GREEN}✓ Job created: $JOB_ID${NC}"
echo ""

# Test 3: Check status
echo "Test 3: Monitor Job Status"
echo "Job ID: $JOB_ID"
echo ""

MAX_WAIT=600  # 10 minutes
ELAPSED=0
INTERVAL=5

while [ $ELAPSED -lt $MAX_WAIT ]; do
    STATUS_RESPONSE=$(curl -s "$API_URL/api/v1/status/$JOB_ID")
    STATUS=$(echo "$STATUS_RESPONSE" | python3 -c "import sys, json; print(json.load(sys.stdin).get('status', ''))")
    PROGRESS=$(echo "$STATUS_RESPONSE" | python3 -c "import sys, json; print(json.load(sys.stdin).get('progress', ''))")
    
    echo -e "${YELLOW}Status: $STATUS${NC}"
    if [ ! -z "$PROGRESS" ]; then
        echo "Progress: $PROGRESS"
    fi
    
    if [ "$STATUS" == "finished" ]; then
        echo -e "${GREEN}✓ Job completed successfully!${NC}"
        echo ""
        echo "Full response:"
        echo "$STATUS_RESPONSE" | python3 -m json.tool
        echo ""
        
        # Test 4: Download video
        echo "Test 4: Download Video"
        VIDEO_FILE="test_video_${JOB_ID}.mp4"
        curl -s "$API_URL/api/v1/video/$JOB_ID" -o "$VIDEO_FILE"
        
        if [ -f "$VIDEO_FILE" ] && [ -s "$VIDEO_FILE" ]; then
            FILE_SIZE=$(ls -lh "$VIDEO_FILE" | awk '{print $5}')
            echo -e "${GREEN}✓ Video downloaded: $VIDEO_FILE ($FILE_SIZE)${NC}"
            echo ""
            echo "You can play the video with:"
            echo "  open $VIDEO_FILE  (macOS)"
            echo "  xdg-open $VIDEO_FILE  (Linux)"
        else
            echo -e "${RED}✗ Failed to download video${NC}"
        fi
        
        exit 0
    elif [ "$STATUS" == "failed" ]; then
        echo -e "${RED}✗ Job failed${NC}"
        echo "$STATUS_RESPONSE" | python3 -m json.tool
        exit 1
    fi
    
    sleep $INTERVAL
    ELAPSED=$((ELAPSED + INTERVAL))
    echo ""
done

echo -e "${RED}✗ Timeout waiting for job completion${NC}"
exit 1
