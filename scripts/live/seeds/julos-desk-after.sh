# Sourced by capture.sh (CAP_AFTER) after the JulOS walkthrough seed: the person's desk as the desk's own door stores it (POST /api/desk), the way the script of the desk does.
# Throwaway account, made-up apps. Needs $address, $JAR.
curl -s -o /dev/null -c "$JAR" -b "$JAR" "$address/"      # the page sets the mark of this device (the cookie that keys the layout)
desk(){ echo "desk $1: $(curl -s -o /dev/null -w '%{http_code}' -c "$JAR" -b "$JAR" -H 'X-Base: 1' -H "Origin: $address" -H 'Content-Type: application/json' -d "$2" "$address/api/desk")"; }
# the app memory of the desk loads the seed's apps every 20 s: wait for it
sleep 25
desk folder '{"kind":"folder","name":"Werkzeuge","apps":["julos.store","julos.centre"]}'
# windows of this device: a page of JulOS itself (the title bar shows JulOS's own icon) and the linked app Calendar (a foreign app, a letter)
desk windows '{"kind":"windows","windows":[{"app":"julos","href":"/hosts","x":0.12,"y":0.06,"w":0.44,"h":0.62,"state":"normal"},{"app":"00000000-0000-7000-8000-0000000000f1","href":"https://calendar.example/","x":0.46,"y":0.2,"w":0.42,"h":0.56,"state":"normal"}]}'
