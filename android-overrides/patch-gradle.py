# Debug APK'yı depodaki sabit anahtarla imzala, böylece güncellemeler eskisinin üzerine kurulur.
p = 'android/app/build.gradle'
s = open(p).read()
block = '''android {
    signingConfigs {
        fixed {
            storeFile file("../../android-overrides/debug.keystore")
            storePassword "android"
            keyAlias "androiddebugkey"
            keyPassword "android"
        }
    }
    buildTypes {
        debug { signingConfig signingConfigs.fixed }
    }
'''
assert s.count('android {') >= 1
s = s.replace('android {', block, 1)
open(p, 'w').write(s)
print('build.gradle imza ayarı eklendi')
