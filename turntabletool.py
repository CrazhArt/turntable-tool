import maya.cmds as cmds
import math

def create_turntable_animation(radius, frames, angle_offset, invert_animation):
    selected_obj = cmds.ls(selection=True)
    if not selected_obj:
        cmds.error("No object selected for turntable animation.")

    obj_position = cmds.xform(selected_obj[0], q=True, ws=True, t=True)

    camera = cmds.camera()[0]

    cmds.xform(camera, ws=True, t=(obj_position[0] + radius, obj_position[1], obj_position[2]))

    cmds.aimConstraint(selected_obj[0], camera, aimVector=(0, 0, -1), upVector=(0, 1, 0), \
                       worldUpType="vector", worldUpVector=(0, 1, 0))

    for frame in range(0, frames + 1):
        angle = math.radians(((frame / frames) * 360 + angle_offset) % 360)
        if invert_animation:
            angle = -angle

        x = obj_position[0] + radius * math.cos(angle)
        z = obj_position[2] + radius * math.sin(angle)

        cmds.xform(camera, ws=True, t=(x, obj_position[1], z))

        cmds.setKeyframe(camera, attribute="translateX", t=frame)
        cmds.setKeyframe(camera, attribute="translateZ", t=frame)

    cmds.playbackOptions(min=0, max=frames)


def turntableGUI():
    if cmds.window("turntableUI", exists=True):
        cmds.deleteUI("turntableUI", window=True)

    window = cmds.window("turntableUI", title="Turntable Animation", widthHeight=(300, 220))

    cmds.columnLayout(adjustableColumn=False)

    cmds.text(label="Turntable Animation Settings")

    radius_field = cmds.floatFieldGrp(label="Radius:", value1=10.0)
    frames_field = cmds.intFieldGrp(label="Frames:", value1=60)
    offset_field = cmds.floatFieldGrp(label="Angle Offset (°):", value1=0.0)

    invert_checkbox = cmds.checkBox(label="Invert Animation", value=False)

    cmds.button(label="Create Turntable Animation", 
                command=lambda x: create_turntable_animation(
                    cmds.floatFieldGrp(radius_field, q=True, value1=True),
                    cmds.intFieldGrp(frames_field, q=True, value1=True),
                    cmds.floatFieldGrp(offset_field, q=True, value1=True),
                    cmds.checkBox(invert_checkbox, q=True, value=True)
                ))

    cmds.showWindow(window)


# import turntabletool
# import importlib
# importlib.reload(turntabletool)

# win=turntabletool.turntableGUI()
# win.show()