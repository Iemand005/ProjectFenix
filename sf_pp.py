import json
d = json.load(open('build/desktop-meta/compile_commands.json'))
for e in d:
    if e['file'].replace('\\', '/').endswith('SuperFlight/main.cpp'):
        cmd = e['command']
        cmd = cmd.replace(' /c ', ' /P ').replace(' /showIncludes ', ' ')
        cmd = cmd.replace('/FoSuperFlight\\CMakeFiles\\SuperFlight.dir\\main.cpp.obj', '/FiC:\\Users\\Lasse\\Documents\\Projects\\ProjectFenix\\SuperFlight_pre.i')
        cmd = cmd.replace('/FdSuperFlight\\CMakeFiles\\SuperFlight.dir\\', '')
        open('pp.bat', 'w').write('@echo off\r\ncall "C:\\Program Files\\Microsoft Visual Studio\\18\\Community\\Common7\\Tools\\VsDevCmd.bat" -arch=x64 -host_arch=x64 >nul\r\ncd /d ' + e['directory'] + '\r\n' + cmd + '\r\n')
        print("written")
        break
