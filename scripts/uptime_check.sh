#!/bin/bash

URL="http://localhost:3100/health"
BOT_TOKEN="8730585846:AAE1mn0jHQm-DIVg9tgg9yhOIo5PzXP-kN8"
CHAT_ID="-1003614627963"

send_alert() {
    curl -s -X POST "https://api.telegram.org/bot${BOT_TOKEN}/sendMessage" \
        -d chat_id="${CHAT_ID}" \
        -d text="🚨 *ALERT*: $1" \
        -d parse_mode="Markdown"
}

response=$(curl -s -o /dev/null -w "%{http_code}" --max-time 5 "$URL")

if [ "$response" != "200" ]; then
    send_alert "Service DOWN! Status: $response"
    echo "ALERT sent - Status: $response"
else
    echo "OK - Service healthy (Status: $response)"
fi
