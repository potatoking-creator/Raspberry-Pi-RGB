#!/bin/bash

SENSOR="/sys/bus/iio/devices/iio:device0/in_intensity_red_raw"

GPIO=17
GPIO_PATH="sys/class/gpio/gpio$GPIO"

SCHWELLE=6000

while true;
do
        VALUE=$(cat $SENSOR)
        echo "Wert: $VALUE"

        if [ $VALUE -gt $SCHWELLE ]; then
                gpio -g write 17 1
                echo "LED AN"
        else
                gpio -g write 17 0
                echo "LED AUS"
        fi

        sleep 0.2

done
