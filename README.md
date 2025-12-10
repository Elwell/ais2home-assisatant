# AIS to Home Assistant thingy

All of the receiving heavy lifting is done by AIS-Catcher - see [web frontend](https://www.aiscatcher.org) or [git repo](https://github.com/jvde-github/AIS-catcher/) for more info. All I'm doing here is subscribing to the `ais/data` MQTT stream and watching for vessels of interest to plot them onto my Home Assistant instance

## Requirements
Python and the eclipse paho mqtt libaries to subscribe. Posting is with standard webhook, so I've used flask but feel free to swap with whatever the new hotness is

## Configuration

