# trace generated using paraview version 6.0.0
#import paraview
#paraview.compatibility.major = 6
#paraview.compatibility.minor = 0

#### import the simple module from the paraview
from paraview.simple import *
#### disable automatic camera reset on 'Show'
paraview.simple._DisableFirstRenderCameraReset()

# find source
axisAlignedReflectionFilter1 = FindSource('AxisAlignedReflectionFilter1')

# set active source
SetActiveSource(axisAlignedReflectionFilter1)

# get active view
renderView1 = GetActiveViewOrCreate('RenderView')

# get display properties
axisAlignedReflectionFilter1Display = GetRepresentation(axisAlignedReflectionFilter1, view=renderView1)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.5721586996308771, 0.4694676461498771, 0.4699292403224474],
    CameraFocalPoint=[0.7264767059892195, -0.1550044196429068, -0.1594428624471116],
    CameraViewUp=[0.38130928336214986, -0.12954717918910658, 0.9153254933552267],
    CameraParallelScale=0.40697420697758974,
)

# set scalar coloring
ColorBy(axisAlignedReflectionFilter1Display, ('CELLS', 'Cp'))

# rescale color and/or opacity maps used to include current data range
axisAlignedReflectionFilter1Display.RescaleTransferFunctionToDataRange(True, False)

# show color bar/color legend
axisAlignedReflectionFilter1Display.SetScalarBarVisibility(renderView1, True)

# get color transfer function/color map for 'Cp'
cpLUT = GetColorTransferFunction('Cp')

# get opacity transfer function/opacity map for 'Cp'
cpPWF = GetOpacityTransferFunction('Cp')

# get 2D transfer function for 'Cp'
cpTF2D = GetTransferFunction2D('Cp')
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.5721586996308771, 0.4694676461498771, 0.4699292403224474],
    CameraFocalPoint=[0.7264767059892195, -0.1550044196429068, -0.1594428624471116],
    CameraViewUp=[0.38130928336214986, -0.12954717918910658, 0.9153254933552267],
    CameraParallelScale=0.40697420697758974,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.5721586996308771, 0.4694676461498771, 0.4699292403224474],
    CameraFocalPoint=[0.7264767059892195, -0.1550044196429068, -0.1594428624471116],
    CameraViewUp=[0.38130928336214986, -0.12954717918910658, 0.9153254933552267],
    CameraParallelScale=0.40697420697758974,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.5721586996308771, 0.4694676461498771, 0.4699292403224474],
    CameraFocalPoint=[0.7264767059892195, -0.1550044196429068, -0.1594428624471116],
    CameraViewUp=[0.38130928336214986, -0.12954717918910658, 0.9153254933552267],
    CameraParallelScale=0.40697420697758974,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.5721586996308771, 0.4694676461498771, 0.4699292403224474],
    CameraFocalPoint=[0.7264767059892195, -0.1550044196429068, -0.1594428624471116],
    CameraViewUp=[0.38130928336214986, -0.12954717918910658, 0.9153254933552267],
    CameraParallelScale=0.40697420697758974,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.5721586996308771, 0.4694676461498771, 0.4699292403224474],
    CameraFocalPoint=[0.7264767059892195, -0.1550044196429068, -0.1594428624471116],
    CameraViewUp=[0.38130928336214986, -0.12954717918910658, 0.9153254933552267],
    CameraParallelScale=0.40697420697758974,
)

# Apply a preset using its name. Note this may not work as expected when presets have duplicate names.
cpLUT.ApplyPreset('Cool to Warm', True)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.5721586996308771, 0.4694676461498771, 0.4699292403224474],
    CameraFocalPoint=[0.7264767059892195, -0.1550044196429068, -0.1594428624471116],
    CameraViewUp=[0.38130928336214986, -0.12954717918910658, 0.9153254933552267],
    CameraParallelScale=0.40697420697758974,
)

# Properties modified on cpLUT
cpLUT.ColorSpace = 'RGB'
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.5721586996308771, 0.4694676461498771, 0.4699292403224474],
    CameraFocalPoint=[0.7264767059892195, -0.1550044196429068, -0.1594428624471116],
    CameraViewUp=[0.38130928336214986, -0.12954717918910658, 0.9153254933552267],
    CameraParallelScale=0.40697420697758974,
)

# Properties modified on cpLUT
cpLUT.RGBPoints = [
    # scalar, red, green, blue
    -2.6077396869659424, 0.23137254902, 0.298039215686, 0.752941176471,
    -0.796372, 0.865, 0.865, 0.865,
    1.0149959325790405, 0.705882352941, 0.0156862745098, 0.149019607843,
]
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.5721586996308771, 0.4694676461498771, 0.4699292403224474],
    CameraFocalPoint=[0.7264767059892195, -0.1550044196429068, -0.1594428624471116],
    CameraViewUp=[0.38130928336214986, -0.12954717918910658, 0.9153254933552267],
    CameraParallelScale=0.40697420697758974,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.5721586996308771, 0.4694676461498771, 0.4699292403224474],
    CameraFocalPoint=[0.7264767059892195, -0.1550044196429068, -0.1594428624471116],
    CameraViewUp=[0.38130928336214986, -0.12954717918910658, 0.9153254933552267],
    CameraParallelScale=0.40697420697758974,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.5721586996308771, 0.4694676461498771, 0.4699292403224474],
    CameraFocalPoint=[0.7264767059892195, -0.1550044196429068, -0.1594428624471116],
    CameraViewUp=[0.38130928336214986, -0.12954717918910658, 0.9153254933552267],
    CameraParallelScale=0.40697420697758974,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.5721586996308771, 0.4694676461498771, 0.4699292403224474],
    CameraFocalPoint=[0.7264767059892195, -0.1550044196429068, -0.1594428624471116],
    CameraViewUp=[0.38130928336214986, -0.12954717918910658, 0.9153254933552267],
    CameraParallelScale=0.40697420697758974,
)

# Rescale transfer function
cpLUT.RescaleTransferFunction(-3.0, 1.0)

# Rescale transfer function
cpPWF.RescaleTransferFunction(-3.0, 1.0)

# Rescale 2D transfer function
cpTF2D.RescaleTransferFunction(-3.0, 1.0, 0.0, 1.0)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.5721586996308771, 0.4694676461498771, 0.4699292403224474],
    CameraFocalPoint=[0.7264767059892195, -0.1550044196429068, -0.1594428624471116],
    CameraViewUp=[0.38130928336214986, -0.12954717918910658, 0.9153254933552267],
    CameraParallelScale=0.40697420697758974,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.5721586996308771, 0.4694676461498771, 0.4699292403224474],
    CameraFocalPoint=[0.7264767059892195, -0.1550044196429068, -0.1594428624471116],
    CameraViewUp=[0.38130928336214986, -0.12954717918910658, 0.9153254933552267],
    CameraParallelScale=0.40697420697758974,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.5721586996308771, 0.4694676461498771, 0.4699292403224474],
    CameraFocalPoint=[0.7264767059892195, -0.1550044196429068, -0.1594428624471116],
    CameraViewUp=[0.38130928336214986, -0.12954717918910658, 0.9153254933552267],
    CameraParallelScale=0.40697420697758974,
)

# Properties modified on cpLUT
cpLUT.RGBPoints = [
    # scalar, red, green, blue
    -3.0, 0.23137254902, 0.298039215686, 0.752941176471,
    0.0, 0.865, 0.865, 0.865,
    1.0, 0.705882352941, 0.0156862745098, 0.149019607843,
]
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.5721586996308771, 0.4694676461498771, 0.4699292403224474],
    CameraFocalPoint=[0.7264767059892195, -0.1550044196429068, -0.1594428624471116],
    CameraViewUp=[0.38130928336214986, -0.12954717918910658, 0.9153254933552267],
    CameraParallelScale=0.40697420697758974,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.5721586996308771, 0.4694676461498771, 0.4699292403224474],
    CameraFocalPoint=[0.7264767059892195, -0.1550044196429068, -0.1594428624471116],
    CameraViewUp=[0.38130928336214986, -0.12954717918910658, 0.9153254933552267],
    CameraParallelScale=0.40697420697758974,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.5721586996308771, 0.4694676461498771, 0.4699292403224474],
    CameraFocalPoint=[0.7264767059892195, -0.1550044196429068, -0.1594428624471116],
    CameraViewUp=[0.38130928336214986, -0.12954717918910658, 0.9153254933552267],
    CameraParallelScale=0.40697420697758974,
)

# get color legend/bar for cpLUT in view renderView1
cpLUTColorBar = GetScalarBar(cpLUT, renderView1)

# Properties modified on cpLUTColorBar
cpLUTColorBar.Set(
    AutoOrient=0,
    Orientation='Horizontal',
    WindowLocation='Lower Center',
    Title='$C_p$',
    HorizontalTitle=1,
    TitleColor=[0.0, 0.0, 0.0],
    LabelColor=[0.0, 0.0, 0.0],
    ScalarBarLength=0.75,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.5721586996308771, 0.4694676461498771, 0.4699292403224474],
    CameraFocalPoint=[0.7264767059892195, -0.1550044196429068, -0.1594428624471116],
    CameraViewUp=[0.38130928336214986, -0.12954717918910658, 0.9153254933552267],
    CameraParallelScale=0.40697420697758974,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.5721586996308771, 0.4694676461498771, 0.4699292403224474],
    CameraFocalPoint=[0.7264767059892195, -0.1550044196429068, -0.1594428624471116],
    CameraViewUp=[0.38130928336214986, -0.12954717918910658, 0.9153254933552267],
    CameraParallelScale=0.40697420697758974,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.5721586996308771, 0.4694676461498771, 0.4699292403224474],
    CameraFocalPoint=[0.7264767059892195, -0.1550044196429068, -0.1594428624471116],
    CameraViewUp=[0.38130928336214986, -0.12954717918910658, 0.9153254933552267],
    CameraParallelScale=0.40697420697758974,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.5721586996308771, 0.4694676461498771, 0.4699292403224474],
    CameraFocalPoint=[0.7264767059892195, -0.1550044196429068, -0.1594428624471116],
    CameraViewUp=[0.38130928336214986, -0.12954717918910658, 0.9153254933552267],
    CameraParallelScale=0.40697420697758974,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.5721586996308771, 0.4694676461498771, 0.4699292403224474],
    CameraFocalPoint=[0.7264767059892195, -0.1550044196429068, -0.1594428624471116],
    CameraViewUp=[0.38130928336214986, -0.12954717918910658, 0.9153254933552267],
    CameraParallelScale=0.40697420697758974,
)

# Properties modified on axisAlignedReflectionFilter1Display
axisAlignedReflectionFilter1Display.Luminosity = 100.0
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.5721586996308771, 0.4694676461498771, 0.4699292403224474],
    CameraFocalPoint=[0.7264767059892195, -0.1550044196429068, -0.1594428624471116],
    CameraViewUp=[0.38130928336214986, -0.12954717918910658, 0.9153254933552267],
    CameraParallelScale=0.40697420697758974,
)

# Properties modified on axisAlignedReflectionFilter1Display
axisAlignedReflectionFilter1Display.Luminosity = 0.0
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.5721586996308771, 0.4694676461498771, 0.4699292403224474],
    CameraFocalPoint=[0.7264767059892195, -0.1550044196429068, -0.1594428624471116],
    CameraViewUp=[0.38130928336214986, -0.12954717918910658, 0.9153254933552267],
    CameraParallelScale=0.40697420697758974,
)

# Properties modified on axisAlignedReflectionFilter1Display
axisAlignedReflectionFilter1Display.Ambient = 1.0
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.5721586996308771, 0.4694676461498771, 0.4699292403224474],
    CameraFocalPoint=[0.7264767059892195, -0.1550044196429068, -0.1594428624471116],
    CameraViewUp=[0.38130928336214986, -0.12954717918910658, 0.9153254933552267],
    CameraParallelScale=0.40697420697758974,
)

# Properties modified on axisAlignedReflectionFilter1Display
axisAlignedReflectionFilter1Display.Ambient = 0.0
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.5721586996308771, 0.4694676461498771, 0.4699292403224474],
    CameraFocalPoint=[0.7264767059892195, -0.1550044196429068, -0.1594428624471116],
    CameraViewUp=[0.38130928336214986, -0.12954717918910658, 0.9153254933552267],
    CameraParallelScale=0.40697420697758974,
)

# Properties modified on axisAlignedReflectionFilter1Display
axisAlignedReflectionFilter1Display.ComputePointNormals = 1
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.5721586996308771, 0.4694676461498771, 0.4699292403224474],
    CameraFocalPoint=[0.7264767059892195, -0.1550044196429068, -0.1594428624471116],
    CameraViewUp=[0.38130928336214986, -0.12954717918910658, 0.9153254933552267],
    CameraParallelScale=0.40697420697758974,
)

# Properties modified on renderView1
renderView1.UseColorPaletteForBackground = 0

# get the material library
materialLibrary1 = GetMaterialLibrary()
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.5721586996308771, 0.4694676461498771, 0.4699292403224474],
    CameraFocalPoint=[0.7264767059892195, -0.1550044196429068, -0.1594428624471116],
    CameraViewUp=[0.38130928336214986, -0.12954717918910658, 0.9153254933552267],
    CameraParallelScale=0.40697420697758974,
)

# Properties modified on renderView1
renderView1.Background = [1.0, 1.0, 1.0]
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.5721586996308771, 0.4694676461498771, 0.4699292403224474],
    CameraFocalPoint=[0.7264767059892195, -0.1550044196429068, -0.1594428624471116],
    CameraViewUp=[0.38130928336214986, -0.12954717918910658, 0.9153254933552267],
    CameraParallelScale=0.40697420697758974,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.5721586996308771, 0.4694676461498771, 0.4699292403224474],
    CameraFocalPoint=[0.7264767059892195, -0.1550044196429068, -0.1594428624471116],
    CameraViewUp=[0.38130928336214986, -0.12954717918910658, 0.9153254933552267],
    CameraParallelScale=0.40697420697758974,
)

# Properties modified on renderView1
renderView1.OrientationAxesVisibility = 0
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.5721586996308771, 0.4694676461498771, 0.4699292403224474],
    CameraFocalPoint=[0.7264767059892195, -0.1550044196429068, -0.1594428624471116],
    CameraViewUp=[0.38130928336214986, -0.12954717918910658, 0.9153254933552267],
    CameraParallelScale=0.40697420697758974,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.5721586996308771, 0.4694676461498771, 0.4699292403224474],
    CameraFocalPoint=[0.7264767059892195, -0.1550044196429068, -0.1594428624471116],
    CameraViewUp=[0.38130928336214986, -0.12954717918910658, 0.9153254933552267],
    CameraParallelScale=0.40697420697758974,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.5721586996308771, 0.4694676461498771, 0.4699292403224474],
    CameraFocalPoint=[0.7264767059892195, -0.1550044196429068, -0.1594428624471116],
    CameraViewUp=[0.38130928336214986, -0.12954717918910658, 0.9153254933552267],
    CameraParallelScale=0.40697420697758974,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.5721586996308771, 0.4694676461498771, 0.4699292403224474],
    CameraFocalPoint=[0.7264767059892195, -0.1550044196429068, -0.1594428624471116],
    CameraViewUp=[0.38130928336214986, -0.12954717918910658, 0.9153254933552267],
    CameraParallelScale=0.40697420697758974,
)

renderView1.ResetActiveCameraToNegativeZ()

# reset view to fit data
renderView1.ResetCamera(False, 0.9)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[0.37482181191444397, 0.0, 1.864177737626399],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraParallelScale=0.4683155217570028,
)

#change interaction mode for render view
renderView1.InteractionMode = '2D'
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, 1.864177737626399],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraParallelScale=0.4683155217570028,
)

renderView1.AdjustRoll(90.0)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, 1.864177737626399],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4683155217570028,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, 1.864177737626399],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4683155217570028,
)

# create a new 'Contour'
contour1 = Contour(registrationName='Contour1', Input=axisAlignedReflectionFilter1)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, 1.864177737626399],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4683155217570028,
)

# find source
aircraftvtp = FindSource('aircraft.vtp')

# Properties modified on contour1
contour1.Isosurfaces = [-3.0, -2.75, -2.5, -2.25, -2.0, -1.75, -1.5, -1.25, -1.0, -0.75, -0.5, 0.0, 0.25, 0.5, 0.75, 1.0, -0.25]

# show data in view
contour1Display = Show(contour1, renderView1, 'GeometryRepresentation')

# trace defaults for the display properties.
contour1Display.Representation = 'Surface'

# hide data in view
Hide(axisAlignedReflectionFilter1, renderView1)

# show color bar/color legend
contour1Display.SetScalarBarVisibility(renderView1, True)

# update the view to ensure updated data information
renderView1.Update()
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, 1.864177737626399],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4683155217570028,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, 1.864177737626399],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4683155217570028,
)

# Properties modified on contour1Display
contour1Display.LineWidth = 3.0
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, 1.864177737626399],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4683155217570028,
)

# set active source
SetActiveSource(axisAlignedReflectionFilter1)

# show data in view
axisAlignedReflectionFilter1Display = Show(axisAlignedReflectionFilter1, renderView1, 'GeometryRepresentation')

# show color bar/color legend
axisAlignedReflectionFilter1Display.SetScalarBarVisibility(renderView1, True)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, 1.864177737626399],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4683155217570028,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.3475743633758544, 0.0, 1.864177737626399],
    CameraFocalPoint=[0.3475743633758544, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4683155217570028,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.3475743633758544, 0.0, 1.864177737626399],
    CameraFocalPoint=[0.3475743633758544, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4683155217570028,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.3475743633758544, 0.0, 1.864177737626399],
    CameraFocalPoint=[0.3475743633758544, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4683155217570028,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.3475743633758544, 0.0, 1.864177737626399],
    CameraFocalPoint=[0.3475743633758544, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4683155217570028,
)

# get layout
layout1 = GetLayout()

# split cell
layout1.SplitHorizontal(0, 0.5)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.3475743633758544, 0.0, 1.864177737626399],
    CameraFocalPoint=[0.3475743633758544, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4683155217570028,
)

# set active view
SetActiveView(None)

# set active view
SetActiveView(renderView1)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.33395063910655975, 0.0034059310673236567, 1.864177737626399],
    CameraFocalPoint=[0.33395063910655975, 0.0034059310673236567, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4683155217570028,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.33395063910655975, 0.0034059310673236567, 1.864177737626399],
    CameraFocalPoint=[0.33395063910655975, 0.0034059310673236567, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4683155217570028,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.32486815626036325, 0.004541241423098209, 1.864177737626399],
    CameraFocalPoint=[0.32486815626036325, 0.004541241423098209, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4683155217570028,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.32486815626036325, 0.004541241423098209, 1.864177737626399],
    CameraFocalPoint=[0.32486815626036325, 0.004541241423098209, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4144479204066906,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.3168303784100517, 0.004541241423098209, 1.864177737626399],
    CameraFocalPoint=[0.3168303784100517, 0.004541241423098209, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4144479204066906,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.3168303784100517, 0.004541241423098209, 1.864177737626399],
    CameraFocalPoint=[0.3168303784100517, 0.004541241423098209, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4243487432220441,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.3260888964439872, 0.005569965649091043, 1.864177737626399],
    CameraFocalPoint=[0.3260888964439872, 0.005569965649091043, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4243487432220441,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.3260888964439872, 0.005569965649091043, 1.864177737626399],
    CameraFocalPoint=[0.3260888964439872, 0.005569965649091043, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4344889560605627,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.3260888964439872, 0.0034633525287974054, 1.864177737626399],
    CameraFocalPoint=[0.3260888964439872, 0.0034633525287974054, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4344889560605627,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.3260888964439872, 0.0034633525287974054, 1.864177737626399],
    CameraFocalPoint=[0.3260888964439872, 0.0034633525287974054, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.42896929395221517,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.3260888964439872, 0.0034633525287974054, 1.864177737626399],
    CameraFocalPoint=[0.3260888964439872, 0.0034633525287974054, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.42896929395221517,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.3260888964439872, 0.0034633525287974054, 1.864177737626399],
    CameraFocalPoint=[0.3260888964439872, 0.0034633525287974054, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.42896929395221517,
)

# set active view
SetActiveView(None)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.3260888964439872, 0.0034633525287974054, 1.864177737626399],
    CameraFocalPoint=[0.3260888964439872, 0.0034633525287974054, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.42896929395221517,
)

# get active view
renderView2 = GetActiveViewOrCreate('RenderView')

# Create a new 'Render View'
renderView2_1 = CreateView('RenderView')
renderView2_1.Set(
    StereoType='Crystal Eyes',
    CameraFocalDisk=1.0,
    BackEnd='OSPRay raycaster',
    OSPRayMaterialLibrary=materialLibrary1,
)

# show data in view
axisAlignedReflectionFilter1Display_1 = Show(axisAlignedReflectionFilter1, renderView2_1, 'GeometryRepresentation')

# trace defaults for the display properties.
axisAlignedReflectionFilter1Display_1.Representation = 'Surface'

# add view to a layout so it's visible in UI
AssignViewToLayout(view=renderView2_1, layout=layout1, hint=2)

# reset view to fit data
renderView2_1.ResetCamera(False, 0.9)
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraParallelScale=0.5535247929076322,
)

# set active source
SetActiveSource(contour1)

# show data in view
contour1Display_1 = Show(contour1, renderView2_1, 'GeometryRepresentation')

# trace defaults for the display properties.
contour1Display_1.Representation = 'Surface'

# show color bar/color legend
contour1Display_1.SetScalarBarVisibility(renderView2_1, True)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.3260888964439872, 0.0034633525287974054, 1.864177737626399],
    CameraFocalPoint=[0.3260888964439872, 0.0034633525287974054, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.42896929395221517,
)
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.3260888964439872, 0.0034633525287974054, 1.864177737626399],
    CameraFocalPoint=[0.3260888964439872, 0.0034633525287974054, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.42896929395221517,
)
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.3260888964439872, 0.0034633525287974054, 1.864177737626399],
    CameraFocalPoint=[0.3260888964439872, 0.0034633525287974054, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.42896929395221517,
)

renderView2_1.ResetActiveCameraToPositiveZ()

# reset view to fit data
renderView2_1.ResetCamera(False, 0.9)
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraParallelScale=0.5535247929076322,
)

renderView2_1.AdjustRoll(-90.0)
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.3260888964439872, 0.0034633525287974054, 1.864177737626399],
    CameraFocalPoint=[0.3260888964439872, 0.0034633525287974054, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.42896929395221517,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.3260888964439872, 0.0034633525287974054, 1.864177737626399],
    CameraFocalPoint=[0.3260888964439872, 0.0034633525287974054, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.42896929395221517,
)
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.3260888964439872, 0.0034633525287974054, 1.864177737626399],
    CameraFocalPoint=[0.3260888964439872, 0.0034633525287974054, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.42896929395221517,
)

# Properties modified on contour1Display_1
contour1Display_1.LineWidth = 3.0
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)

# Properties modified on contour1Display_1
contour1Display_1.Ambient = 1.0
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)

# Properties modified on contour1Display_1
contour1Display_1.Ambient = 0.0
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)

# Properties modified on renderView2_1
renderView2_1.OrientationAxesVisibility = 0
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)

# Properties modified on renderView2_1
renderView2_1.UseColorPaletteForBackground = 0
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)

# Properties modified on renderView2_1
renderView2_1.Background = [1.0, 1.0, 1.0]
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.3260888964439872, 0.0034633525287974054, 1.864177737626399],
    CameraFocalPoint=[0.3260888964439872, 0.0034633525287974054, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.42896929395221517,
)
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.3260888964439872, 0.0034633525287974054, 1.864177737626399],
    CameraFocalPoint=[0.3260888964439872, 0.0034633525287974054, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.42896929395221517,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.3260888964439872, 0.0034633525287974054, 1.864177737626399],
    CameraFocalPoint=[0.3260888964439872, 0.0034633525287974054, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.42896929395221517,
)
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)

# get color legend/bar for cpLUT in view renderView2_1
cpLUTColorBar_1 = GetScalarBar(cpLUT, renderView2_1)

# Properties modified on cpLUTColorBar_1
cpLUTColorBar_1.Set(
    AutoOrient=0,
    Orientation='Horizontal',
    WindowLocation='Lower Center',
    Title='$C_p$',
    HorizontalTitle=1,
    TitleColor=[0.0, 0.0, 0.0],
    LabelColor=[0.0, 0.0, 0.0],
    ScalarBarLength=0.75,
)
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.3260888964439872, 0.0034633525287974054, 1.864177737626399],
    CameraFocalPoint=[0.3260888964439872, 0.0034633525287974054, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.42896929395221517,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.3260888964439872, 0.0034633525287974054, 1.864177737626399],
    CameraFocalPoint=[0.3260888964439872, 0.0034633525287974054, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.42896929395221517,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.3260888964439872, 0.0034633525287974054, 1.864177737626399],
    CameraFocalPoint=[0.3260888964439872, 0.0034633525287974054, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.42896929395221517,
)
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.3260888964439872, 0.0034633525287974054, 1.864177737626399],
    CameraFocalPoint=[0.3260888964439872, 0.0034633525287974054, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.42896929395221517,
)
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    CameraPosition=[0.37482181191444397, 0.0, -1.938855457992603],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.1793459928922963],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    CameraPosition=[-0.2662435606733675, -0.12184590407822249, -1.8290362138068186],
    CameraFocalPoint=[0.4148885340874875, 0.007615394927537943, 0.1724822667667009],
    CameraViewUp=[0.9468679464631498, -0.014150509069744502, -0.3213111499057027],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    CameraPosition=[-0.2662435606733675, -0.12184590407822249, -1.8290362138068186],
    CameraFocalPoint=[0.4148885340874875, 0.007615394927537943, 0.1724822667667009],
    CameraViewUp=[0.9468679464631498, -0.014150509069744502, -0.3213111499057027],
    CameraParallelScale=0.5535247929076322,
)

#change interaction mode for render view
renderView2_1.InteractionMode = '2D'
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    InteractionMode='2D',
    CameraPosition=[-0.2662435606733675, -0.12184590407822249, -1.8290362138068186],
    CameraFocalPoint=[0.4148885340874875, 0.007615394927537943, 0.1724822667667009],
    CameraViewUp=[0.9468679464631498, -0.014150509069744502, -0.3213111499057027],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    InteractionMode='2D',
    CameraPosition=[-0.2662435606733675, -0.12184590407822249, -1.8290362138068186],
    CameraFocalPoint=[0.4148885340874875, 0.007615394927537943, 0.1724822667667009],
    CameraViewUp=[0.9468679464631498, -0.014150509069744502, -0.3213111499057027],
    CameraParallelScale=0.5535247929076322,
)

renderView2_1.ResetActiveCameraToNegativeZ()

# reset view to fit data
renderView2_1.ResetCamera(False, 0.9)
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraParallelScale=0.5535247929076322,
)

renderView2_1.ResetActiveCameraToPositiveZ()

# reset view to fit data
renderView2_1.ResetCamera(False, 0.9)
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraParallelScale=0.5535247929076322,
)

renderView2_1.AdjustRoll(-90.0)
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5043119360266726,
)
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    InteractionMode='2D',
    CameraPosition=[0.32591883629973606, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.32591883629973606, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5043119360266726,
)
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    InteractionMode='2D',
    CameraPosition=[0.32591883629973606, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.32591883629973606, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4398078074466081,
)
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    InteractionMode='2D',
    CameraPosition=[0.3323160407716867, -0.0031986022359753313, -2.0634559425270167],
    CameraFocalPoint=[0.3323160407716867, -0.0031986022359753313, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4398078074466081,
)
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    InteractionMode='2D',
    CameraPosition=[0.3323160407716867, -0.0031986022359753313, -2.0634559425270167],
    CameraFocalPoint=[0.3323160407716867, -0.0031986022359753313, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4248492661217057,
)
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    InteractionMode='2D',
    CameraPosition=[0.32510647746780325, -0.00422853985081583, -2.0634559425270167],
    CameraFocalPoint=[0.32510647746780325, -0.00422853985081583, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4248492661217057,
)
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    InteractionMode='2D',
    CameraPosition=[0.32510647746780325, -0.00422853985081583, -2.0634559425270167],
    CameraFocalPoint=[0.32510647746780325, -0.00422853985081583, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.43106552032808554,
)
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    InteractionMode='2D',
    CameraPosition=[0.32615148478981076, -0.00527354717282331, -2.0634559425270167],
    CameraFocalPoint=[0.32615148478981076, -0.00527354717282331, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.43106552032808554,
)
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    InteractionMode='2D',
    CameraPosition=[0.32615148478981076, -0.00527354717282331, -2.0634559425270167],
    CameraFocalPoint=[0.32615148478981076, -0.00527354717282331, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.43106552032808554,
)
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    InteractionMode='2D',
    CameraPosition=[0.32615148478981076, -0.00527354717282331, -2.0634559425270167],
    CameraFocalPoint=[0.32615148478981076, -0.00527354717282331, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.43106552032808554,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.3260888964439872, 0.0034633525287974054, 1.864177737626399],
    CameraFocalPoint=[0.3260888964439872, 0.0034633525287974054, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.42896929395221517,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.3260888964439872, 0.0034633525287974054, 1.864177737626399],
    CameraFocalPoint=[0.3260888964439872, 0.0034633525287974054, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.42896929395221517,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.3260888964439872, 0.0034633525287974054, 1.864177737626399],
    CameraFocalPoint=[0.3260888964439872, 0.0034633525287974054, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.42896929395221517,
)
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    InteractionMode='2D',
    CameraPosition=[0.32615148478981076, -0.00527354717282331, -2.0634559425270167],
    CameraFocalPoint=[0.32615148478981076, -0.00527354717282331, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.43106552032808554,
)

# Properties modified on cpLUT
cpLUT.ColorSpace = 'HSV'
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.3260888964439872, 0.0034633525287974054, 1.864177737626399],
    CameraFocalPoint=[0.3260888964439872, 0.0034633525287974054, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.42896929395221517,
)
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    InteractionMode='2D',
    CameraPosition=[0.32615148478981076, -0.00527354717282331, -2.0634559425270167],
    CameraFocalPoint=[0.32615148478981076, -0.00527354717282331, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.43106552032808554,
)

# Properties modified on cpLUT
cpLUT.ColorSpace = 'RGB'
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.3260888964439872, 0.0034633525287974054, 1.864177737626399],
    CameraFocalPoint=[0.3260888964439872, 0.0034633525287974054, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.42896929395221517,
)
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    InteractionMode='2D',
    CameraPosition=[0.32615148478981076, -0.00527354717282331, -2.0634559425270167],
    CameraFocalPoint=[0.32615148478981076, -0.00527354717282331, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.43106552032808554,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.3260888964439872, 0.0034633525287974054, 1.864177737626399],
    CameraFocalPoint=[0.3260888964439872, 0.0034633525287974054, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.42896929395221517,
)
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    InteractionMode='2D',
    CameraPosition=[0.32615148478981076, -0.00527354717282331, -2.0634559425270167],
    CameraFocalPoint=[0.32615148478981076, -0.00527354717282331, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.43106552032808554,
)
# Adjust camera

# current camera placement for renderView2_1
renderView2_1.Set(
    InteractionMode='2D',
    CameraPosition=[0.32615148478981076, -0.00527354717282331, -2.0634559425270167],
    CameraFocalPoint=[0.32615148478981076, -0.00527354717282331, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.43106552032808554,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.3260888964439872, 0.0034633525287974054, 1.864177737626399],
    CameraFocalPoint=[0.3260888964439872, 0.0034633525287974054, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.42896929395221517,
)

#================================================================
# addendum: following script captures some of the application
# state to faithfully reproduce the visualization during playback
#================================================================

#--------------------------------
# saving layout sizes for layouts

# layout/tab size in pixels
layout1.SetSize(1397, 825)

#-----------------------------------
# saving camera placements for views

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.3260888964439872, 0.0034633525287974054, 1.864177737626399],
    CameraFocalPoint=[0.3260888964439872, 0.0034633525287974054, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.42896929395221517,
)

# current camera placement for renderView2_1
renderView2_1.Set(
    InteractionMode='2D',
    CameraPosition=[0.32615148478981076, -0.00527354717282331, -2.0634559425270167],
    CameraFocalPoint=[0.32615148478981076, -0.00527354717282331, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.43106552032808554,
)


##--------------------------------------------
## You may need to add some code at the end of this python script depending on your usage, eg:
#
## Render all views to see them appears
# RenderAllViews()
#
## Interact with the view, usefull when running from pvpython
# Interact()
#
## Save a screenshot of the active view
# SaveScreenshot("path/to/screenshot.png")
#
## Save a screenshot of a layout (multiple splitted view)
# SaveScreenshot("path/to/screenshot.png", GetLayout())
#
## Save all "Extractors" from the pipeline browser
# SaveExtracts()
#
## Save a animation of the current active view
# SaveAnimation()
#
## Please refer to the documentation of paraview.simple
## https://www.paraview.org/paraview-docs/latest/python/paraview.simple.html
##--------------------------------------------