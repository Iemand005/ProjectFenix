import json, subprocess, os
d = json.load(open('build/desktop-meta/compile_commands.json'))
for e in d:
    if e['file'].replace('\\', '/').endswith('SuperFlight/main.cpp'):
        cmd = e['command']
        cmd = cmd.replace(' /c ', ' /P ').replace('-c ', '/P ')
        # add preprocess to file
        cmd = cmd.replace('main.cpp', 'main.cpp')
        cmd = 'cl.exe ' + cmd.split('cl.exe', 1)[1]
        cmd = cmd.replace('/showIncludes', '/FiSuperFlight_pre.i')
        print(cmd[:400])
        break
