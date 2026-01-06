#!/bin/bash
# Test script to verify the hello_world endpoint using curl

URL="http://localhost:5000/hello_world"
EXPECTED_STATUS=200
EXPECTED_KEY="hello"
EXPECTED_VALUE="world"

echo "Testing hello_world endpoint at $URL..."

# Make the curl request and capture response
HTTP_CODE=$(curl -s -o /tmp/curl_response.json -w "%{http_code}" "$URL")
RESPONSE=$(cat /tmp/curl_response.json)

# Check if curl was successful
if [ $? -ne 0 ]; then
    echo "Error: Failed to connect to $URL"
    echo "Make sure the Flask app is running on port 5000."
    exit 1
fi

# Verify HTTP status code
if [ "$HTTP_CODE" -ne "$EXPECTED_STATUS" ]; then
    echo "FAILED: Expected HTTP status $EXPECTED_STATUS, got $HTTP_CODE"
    echo "Response: $RESPONSE"
    exit 1
fi

echo "✓ HTTP status code: $HTTP_CODE"

# Verify JSON response contains expected key-value pair
if echo "$RESPONSE" | grep -q "\"$EXPECTED_KEY\"" && echo "$RESPONSE" | grep -q "\"$EXPECTED_VALUE\""; then
    echo "✓ Response contains expected key '$EXPECTED_KEY' and value '$EXPECTED_VALUE'"
    echo "Response: $RESPONSE"
    echo ""
    echo "SUCCESS: All checks passed!"
    exit 0
else
    echo "FAILED: Response does not contain expected key-value pair"
    echo "Expected: {\"$EXPECTED_KEY\": \"$EXPECTED_VALUE\"}"
    echo "Got: $RESPONSE"
    exit 1
fi
