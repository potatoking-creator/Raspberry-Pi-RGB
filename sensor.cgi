#!/bin/bash

echo "ContentType: text/html"
echo ""

SENSOR="/sys/bus/iio/devices/iio:device0/in_intensity_red_raw"
VALUE=$(cat $SENSOR)

echo "<html>"
echo "<head><meta http-equiv='refresh' content='1'></head>"
echo "<body>"

echo "<h1>RGB SENSOR (RED)</h1>"
echo "<p>Wert: $VALUE</p>"

echo "</body>"
echo "<html>"
