import os

base = 'android/app/src/main/java/com/jvchat/app'
os.makedirs(base, exist_ok=True)

plugin = '''package com.jvchat.app;

import android.content.Context;
import android.media.AudioDeviceInfo;
import android.media.AudioManager;
import android.os.Build;

import com.getcapacitor.JSObject;
import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.CapacitorPlugin;

@SuppressWarnings("deprecation")
@CapacitorPlugin(name = "AudioMode")
public class AudioModePlugin extends Plugin {

    private AudioManager am() {
        return (AudioManager) getContext().getSystemService(Context.AUDIO_SERVICE);
    }

    @PluginMethod()
    public void setMode(PluginCall call) {
        String mode = call.getString("mode", "normal");
        AudioManager a = am();
        if (a != null) {
            if ("call".equals(mode)) {
                a.setMode(AudioManager.MODE_IN_COMMUNICATION);
            } else {
                a.setMode(AudioManager.MODE_NORMAL);
            }
        }
        call.resolve();
    }

    @PluginMethod()
    public void setSpeaker(PluginCall call) {
        boolean on = call.getBoolean("on", Boolean.FALSE);
        AudioManager a = am();
        if (a != null) {
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.S) {
                a.setMode(AudioManager.MODE_IN_COMMUNICATION);
                java.util.List<AudioDeviceInfo> devs = a.getAvailableCommunicationDevices();
                AudioDeviceInfo pick = null;
                int want = on ? AudioDeviceInfo.TYPE_BUILTIN_SPEAKER : AudioDeviceInfo.TYPE_BUILTIN_EARPIECE;
                for (AudioDeviceInfo d : devs) {
                    if (d.getType() == want) { pick = d; break; }
                }
                if (pick != null) a.setCommunicationDevice(pick);
            } else {
                a.setSpeakerphoneOn(on);
            }
        }
        JSObject ret = new JSObject();
        ret.put("on", on);
        call.resolve(ret);
    }

    @PluginMethod()
    public void getState(PluginCall call) {
        AudioManager a = am();
        JSObject ret = new JSObject();
        ret.put("speaker", a != null && a.isSpeakerphoneOn());
        ret.put("mode", a != null ? a.getMode() : -1);
        call.resolve(ret);
    }
}
'''

main = '''package com.jvchat.app;

import android.os.Bundle;

import com.getcapacitor.BridgeActivity;

public class MainActivity extends BridgeActivity {
  @Override
  public void onCreate(Bundle savedInstanceState) {
    registerPlugin(AudioModePlugin.class);
    super.onCreate(savedInstanceState);
  }
}
'''

with open(os.path.join(base, 'AudioModePlugin.java'), 'w', encoding='utf-8') as f:
    f.write(plugin)

with open(os.path.join(base, 'MainActivity.java'), 'w', encoding='utf-8') as f:
    f.write(main)

print('Plugin de audio nativo instalado.')
