import sys
import ac
import acsys 

labelabel_dy_rl=0
rpm=0
click_button = 0

def onButtonClick(name, value):
    ac.restart()
    path = "extension/lua/tools/auto_start/start.flag"
    with open(path, "w") as f:
        f.write("start")
    
    
def acMain(ac_version):
    global label_dy_fl, label_dy_fr, label_dy_rl, label_dy_rr, label_load_fl, label_load_fr, label_load_rl, label_load_rr, click_button
    appWindow = ac.newApp("Tyres_Phys")
    ac.setSize(appWindow, 200, 390)
    label_dy_fl = ac.addLabel(appWindow, "")
    ac.setPosition(label_dy_fl, 3, 30)
    ac.setFontSize(label_dy_fl, 25)
    
    label_dy_fr = ac.addLabel(appWindow, "")
    ac.setPosition(label_dy_fr, 3, 70)
    ac.setFontSize(label_dy_fr, 25)
    
    label_dy_rl = ac.addLabel(appWindow, "")
    ac.setPosition(label_dy_rl, 3, 110)
    ac.setFontSize(label_dy_rl, 25)
    
    label_dy_rr = ac.addLabel(appWindow, "")
    ac.setPosition(label_dy_rr, 3, 150)
    ac.setFontSize(label_dy_rr, 25)
    
    label_load_fl = ac.addLabel(appWindow, "")
    ac.setPosition(label_load_fl, 3, 190)
    ac.setFontSize(label_load_fl, 25)
    
    label_load_fr = ac.addLabel(appWindow, "")
    ac.setPosition(label_load_fr, 3, 230)
    ac.setFontSize(label_load_fr, 25)
    
    label_load_rl = ac.addLabel(appWindow, "")
    ac.setPosition(label_load_rl, 3, 270)
    ac.setFontSize(label_load_rl, 25)
    
    label_load_rr = ac.addLabel(appWindow, "")
    ac.setPosition(label_load_rr, 3, 310)
    ac.setFontSize(label_load_rr, 25)
    
    click_button = ac.addButton(appWindow, "RESTART")
    ac.setPosition(click_button, 10, 350)
    ac.setSize(click_button, 180, 30)
    ac.addOnClickedListener(click_button, onButtonClick)
    return "Tyres_Phys"

def acUpdate(deltaT):
    global label_dy_fl, label_dy_fr, label_dy_rl, label_dy_rr, label_load_fl, label_load_fr, label_load_rl, label_load_rr
    dy_vector = ac.getCarState(0, acsys.CS.DY)
    load_vector = ac.getCarState(0, acsys.CS.Load)
    dy_fl = round(dy_vector[0], 3)
    dy_fr = round(dy_vector[1], 3)
    dy_rl = round(dy_vector[2], 3)
    dy_rr = round(dy_vector[3], 3)
    load_fl = round(load_vector[0])
    load_fr = round(load_vector[1])
    load_rl = round(load_vector[2])
    load_rr = round(load_vector[3])
    
    #rpms = ac.getCarState(0, acsys.CS.DY)
    ac.setText(label_dy_fl, "DY_FL: {}".format(dy_fl))
    ac.setText(label_dy_fr, "DY_FR: {}".format(dy_fr))
    ac.setText(label_dy_rl, "DY_RL: {}".format(dy_rl))
    ac.setText(label_dy_rr, "DY_RR: {}".format(dy_rr))
    
    ac.setText(label_load_fl, "Load_FL: {}".format(load_fl))
    ac.setText(label_load_fr, "Load_FR: {}".format(load_fr))
    ac.setText(label_load_rl, "Load_RL: {}".format(load_rl))
    ac.setText(label_load_rr, "Load_RR: {}".format(load_rr))
    #if rpms > rpm:
        #rpm = rpms
        #ac.setText(label_dy_rl, "RPMS: {}".format(rpm))