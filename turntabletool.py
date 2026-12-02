import maya.cmds as cmds
import math

def create_turntable_animation(radius, invert_animation):
    selected_obj = cmds.ls(selection=True)

    obj_position = cmds.xform(selected_obj[0], q=True, ws=True, t=True)

    camera = cmds.camera()[0]

    cmds.xform(camera, ws=True, t=(obj_position[0] + radius, obj_position[1], obj_position[2]))

    cmds.aimConstraint(selected_obj[0], camera, aimVector=(0, 0, -1), upVector=(0, 1, 0), \
                       worldUpType="vector", worldUpVector=(0, 1, 0))

    for frame in range(0, 60 + 1):
        angle = math.radians(((frame / 60) * 360) % 360)
        if invert_animation:
            angle = -angle

        x = obj_position[0] + radius * math.cos(angle)
        z = obj_position[2] + radius * math.sin(angle)

        cmds.xform(camera, ws=True, t=(x, obj_position[1], z))

        cmds.setKeyframe(camera, attribute="translateX", t=frame)
        cmds.setKeyframe(camera, attribute="translateZ", t=frame)

    cmds.playbackOptions(min=0, max=60)


def turntableGUI():
    if cmds.window("turntableUI", exists=True):
        cmds.deleteUI("turntableUI", window=True)

    window = cmds.window("turntableUI", title="Turntable Animation", widthHeight=(300, 220))

    cmds.columnLayout(adjustableColumn=False)

    cmds.text(label="Turntable Animation Settings")

    cmds.showWindow(window)


# import turntabletool
# import importlib
# importlib.reload(turntabletool)

# win=turntabletool.turntableGUI()
# win.show()