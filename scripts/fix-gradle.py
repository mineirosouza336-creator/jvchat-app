p = 'android/build.gradle'
s = open(p, encoding='utf-8').read()
if 'com.google.gms:google-services' not in s:
    s = s.replace('dependencies {', "dependencies {\n        classpath 'com.google.gms:google-services:4.4.2'", 1)
    open(p, 'w', encoding='utf-8').write(s)
    print('classpath google-services adicionado')

p2 = 'android/app/build.gradle'
s2 = open(p2, encoding='utf-8').read()
if 'com.google.gms.google-services' not in s2:
    s2 += "\napply plugin: 'com.google.gms.google-services'\n"
    open(p2, 'w', encoding='utf-8').write(s2)
    print('plugin google-services aplicado')
