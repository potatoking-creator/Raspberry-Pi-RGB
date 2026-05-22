#!/bin/bash

echo "Content-type: text/plain"
echo ""

GPIO=17
GPIO_PATH="sys/class/gpio/gpio$GPIO"

CMD="$QUERY_STRING"

case "$CMD" in
	on)
		gpio -g write 17 1
		echo "LED Ein"
		;;
	off)	
		gpio -g write 17 0
                echo "LED Aus"
		;;
esac
