# trace generated using paraview version 6.0.0
#import paraview
#paraview.compatibility.major = 6
#paraview.compatibility.minor = 0

#### import the simple module from the paraview
from paraview.simple import *
#### disable automatic camera reset on 'Show'
paraview.simple._DisableFirstRenderCameraReset()

# get active source.
axisAlignedReflectionFilter1 = GetActiveSource()

# get active view
renderView1 = GetActiveViewOrCreate('RenderView')

# get display properties
axisAlignedReflectionFilter1Display = GetRepresentation(axisAlignedReflectionFilter1, view=renderView1)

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
    CameraPosition=[-0.6515637004513769, 0.763093108117889, 1.0925846925806606],
    CameraFocalPoint=[0.3151723976318204, 0.0049722417263509955, 0.1111558413464661],
    CameraViewUp=[0.5036370473838634, -0.3690067842503869, 0.7811425719288717],
    CameraParallelScale=0.40697420697758974,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.6515637004513769, 0.763093108117889, 1.0925846925806606],
    CameraFocalPoint=[0.3151723976318204, 0.0049722417263509955, 0.1111558413464661],
    CameraViewUp=[0.5036370473838634, -0.3690067842503869, 0.7811425719288717],
    CameraParallelScale=0.40697420697758974,
)

# get layout
layout1 = GetLayout()

# split cell
layout1.SplitHorizontal(0, 0.5)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.6515637004513769, 0.763093108117889, 1.0925846925806606],
    CameraFocalPoint=[0.3151723976318204, 0.0049722417263509955, 0.1111558413464661],
    CameraViewUp=[0.5036370473838634, -0.3690067842503869, 0.7811425719288717],
    CameraParallelScale=0.40697420697758974,
)

# set active view
SetActiveView(None)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.6515637004513769, 0.763093108117889, 1.0925846925806606],
    CameraFocalPoint=[0.3151723976318204, 0.0049722417263509955, 0.1111558413464661],
    CameraViewUp=[0.5036370473838634, -0.3690067842503869, 0.7811425719288717],
    CameraParallelScale=0.40697420697758974,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.6515637004513769, 0.763093108117889, 1.0925846925806606],
    CameraFocalPoint=[0.3151723976318204, 0.0049722417263509955, 0.1111558413464661],
    CameraViewUp=[0.5036370473838634, -0.3690067842503869, 0.7811425719288717],
    CameraParallelScale=0.40697420697758974,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.6515637004513769, 0.763093108117889, 1.0925846925806606],
    CameraFocalPoint=[0.3151723976318204, 0.0049722417263509955, 0.1111558413464661],
    CameraViewUp=[0.5036370473838634, -0.3690067842503869, 0.7811425719288717],
    CameraParallelScale=0.40697420697758974,
)

# set active source
SetActiveSource(axisAlignedReflectionFilter1)

# get the material library
materialLibrary1 = GetMaterialLibrary()

# Create a new 'Render View'
renderView2 = CreateView('RenderView')
renderView2.Set(
    StereoType='Crystal Eyes',
    CameraFocalDisk=1.0,
    BackEnd='OSPRay raycaster',
    OSPRayMaterialLibrary=materialLibrary1,
)

# show data in view
axisAlignedReflectionFilter1Display_1 = Show(axisAlignedReflectionFilter1, renderView2, 'GeometryRepresentation')

# trace defaults for the display properties.
axisAlignedReflectionFilter1Display_1.Representation = 'Surface'

# add view to a layout so it's visible in UI
AssignViewToLayout(view=renderView2, layout=layout1, hint=2)

# reset view to fit data
renderView2.ResetCamera(False, 0.9)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraParallelScale=0.5535247929076322,
)

# set scalar coloring
ColorBy(axisAlignedReflectionFilter1Display_1, ('CELLS', 'Cp'))

# rescale color and/or opacity maps used to include current data range
axisAlignedReflectionFilter1Display_1.RescaleTransferFunctionToDataRange(True, False)

# show color bar/color legend
axisAlignedReflectionFilter1Display_1.SetScalarBarVisibility(renderView2, True)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.6515637004513769, 0.763093108117889, 1.0925846925806606],
    CameraFocalPoint=[0.3151723976318204, 0.0049722417263509955, 0.1111558413464661],
    CameraViewUp=[0.5036370473838634, -0.3690067842503869, 0.7811425719288717],
    CameraParallelScale=0.40697420697758974,
)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraParallelScale=0.5535247929076322,
)

# set active view
SetActiveView(renderView1)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.6515637004513769, 0.763093108117889, 1.0925846925806606],
    CameraFocalPoint=[0.3151723976318204, 0.0049722417263509955, 0.1111558413464661],
    CameraViewUp=[0.5036370473838634, -0.3690067842503869, 0.7811425719288717],
    CameraParallelScale=0.40697420697758974,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.6515637004513769, 0.763093108117889, 1.0925846925806606],
    CameraFocalPoint=[0.3151723976318204, 0.0049722417263509955, 0.1111558413464661],
    CameraViewUp=[0.5036370473838634, -0.3690067842503869, 0.7811425719288717],
    CameraParallelScale=0.40697420697758974,
)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraParallelScale=0.5535247929076322,
)

#change interaction mode for render view
renderView1.InteractionMode = '2D'
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[-0.6515637004513769, 0.763093108117889, 1.0925846925806606],
    CameraFocalPoint=[0.3151723976318204, 0.0049722417263509955, 0.1111558413464661],
    CameraViewUp=[0.5036370473838634, -0.3690067842503869, 0.7811425719288717],
    CameraParallelScale=0.40697420697758974,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[-0.6515637004513769, 0.763093108117889, 1.0925846925806606],
    CameraFocalPoint=[0.3151723976318204, 0.0049722417263509955, 0.1111558413464661],
    CameraViewUp=[0.5036370473838634, -0.3690067842503869, 0.7811425719288717],
    CameraParallelScale=0.40697420697758974,
)

renderView1.ResetActiveCameraToNegativeZ()

# reset view to fit data
renderView1.ResetCamera(False, 0.9)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraParallelScale=0.5535247929076322,
)

renderView1.AdjustRoll(-90.0)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[-1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)

renderView1.AdjustRoll(-90.0)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[0.0, -1.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)

renderView1.AdjustRoll(-90.0)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)

# set active view
SetActiveView(renderView2)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraParallelScale=0.5535247929076322,
)

renderView2.ResetActiveCameraToNegativeZ()

# reset view to fit data
renderView2.ResetCamera(False, 0.9)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraParallelScale=0.5535247929076322,
)

renderView2.ResetActiveCameraToPositiveZ()

# reset view to fit data
renderView2.ResetCamera(False, 0.9)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraParallelScale=0.5535247929076322,
)

renderView2.AdjustRoll(-90.0)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)

# set active view
SetActiveView(renderView1)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)

# Properties modified on renderView1
renderView1.UseColorPaletteForBackground = 0
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)

# Properties modified on renderView1
renderView1.Background = [1.0, 1.0, 1.0]
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)

# Properties modified on renderView1
renderView1.OrientationAxesVisibility = 0
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)

# Apply a preset using its name. Note this may not work as expected when presets have duplicate names.
cpLUT.ApplyPreset('Viridis (matplotlib)', True)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)

# Properties modified on cpLUT
cpLUT.ColorSpace = 'RGB'
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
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
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)

# set active view
SetActiveView(renderView2)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)

# get color legend/bar for cpLUT in view renderView2
cpLUTColorBar_1 = GetScalarBar(cpLUT, renderView2)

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

# current camera placement for renderView2
renderView2.Set(
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)

# Properties modified on renderView2
renderView2.OrientationAxesVisibility = 0
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)

# Properties modified on renderView2
renderView2.UseColorPaletteForBackground = 0
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)

# Properties modified on renderView2
renderView2.Background = [1.0, 1.0, 1.0]
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)

# set active view
SetActiveView(renderView1)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)

# set active view
SetActiveView(renderView2)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)

#change interaction mode for render view
renderView2.InteractionMode = '2D'
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)

# set active view
SetActiveView(renderView1)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.500185131045624,
)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.500185131045624,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, 2.1729469592427817],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4840338125456462,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.31615104675739597, 0.0023468306062819208, 2.1729469592427817],
    CameraFocalPoint=[0.31615104675739597, 0.0023468306062819208, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4840338125456462,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.31615104675739597, 0.0023468306062819208, 2.1729469592427817],
    CameraFocalPoint=[0.31615104675739597, 0.0023468306062819208, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.42064453264375984,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.3243090013298811, 0.0023468306062819208, 2.1729469592427817],
    CameraFocalPoint=[0.3243090013298811, 0.0023468306062819208, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.42064453264375984,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.3243090013298811, 0.0023468306062819208, 2.1729469592427817],
    CameraFocalPoint=[0.3243090013298811, 0.0023468306062819208, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4291343228097266,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.32847030385409665, 0.005467807499443569, 2.1729469592427817],
    CameraFocalPoint=[0.32847030385409665, 0.005467807499443569, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4291343228097266,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.32847030385409665, 0.005467807499443569, 2.1729469592427817],
    CameraFocalPoint=[0.32847030385409665, 0.005467807499443569, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4291343228097266,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.32847030385409665, 0.005467807499443569, 2.1729469592427817],
    CameraFocalPoint=[0.32847030385409665, 0.005467807499443569, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4291343228097266,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.32847030385409665, 0.005467807499443569, 2.1729469592427817],
    CameraFocalPoint=[0.32847030385409665, 0.005467807499443569, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4291343228097266,
)

# set active view
SetActiveView(renderView2)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.32847030385409665, 0.005467807499443569, 2.1729469592427817],
    CameraFocalPoint=[0.32847030385409665, 0.005467807499443569, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4291343228097266,
)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    InteractionMode='2D',
    CameraPosition=[0.37482181191444397, 0.0, -2.0634559425270167],
    CameraFocalPoint=[0.37482181191444397, 0.0, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    InteractionMode='2D',
    CameraPosition=[0.3533517593410568, -0.005367513143346737, -2.0634559425270167],
    CameraFocalPoint=[0.3533517593410568, -0.005367513143346737, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.5535247929076322,
)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    InteractionMode='2D',
    CameraPosition=[0.3533517593410568, -0.005367513143346737, -2.0634559425270167],
    CameraFocalPoint=[0.3533517593410568, -0.005367513143346737, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4619820808898762,
)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    InteractionMode='2D',
    CameraPosition=[0.3298326715866632, -0.005367513143346737, -2.0634559425270167],
    CameraFocalPoint=[0.3298326715866632, -0.005367513143346737, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4619820808898762,
)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    InteractionMode='2D',
    CameraPosition=[0.3298326715866632, -0.005367513143346737, -2.0634559425270167],
    CameraFocalPoint=[0.3298326715866632, -0.005367513143346737, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4342405498194239,
)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    InteractionMode='2D',
    CameraPosition=[0.3266745584970674, -0.005367513143346737, -2.0634559425270167],
    CameraFocalPoint=[0.3266745584970674, -0.005367513143346737, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4342405498194239,
)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    InteractionMode='2D',
    CameraPosition=[0.3266745584970674, -0.005367513143346737, -2.0634559425270167],
    CameraFocalPoint=[0.3266745584970674, -0.005367513143346737, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4271791837564262,
)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    InteractionMode='2D',
    CameraPosition=[0.3287457302970985, -0.006403099043362316, -2.0634559425270167],
    CameraFocalPoint=[0.3287457302970985, -0.006403099043362316, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4271791837564262,
)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    InteractionMode='2D',
    CameraPosition=[0.3287457302970985, -0.006403099043362316, -2.0634559425270167],
    CameraFocalPoint=[0.3287457302970985, -0.006403099043362316, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4271791837564262,
)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    InteractionMode='2D',
    CameraPosition=[0.3287457302970985, -0.006403099043362316, -2.0634559425270167],
    CameraFocalPoint=[0.3287457302970985, -0.006403099043362316, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4271791837564262,
)

# set active view
SetActiveView(renderView1)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.32847030385409665, 0.005467807499443569, 2.1729469592427817],
    CameraFocalPoint=[0.32847030385409665, 0.005467807499443569, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4291343228097266,
)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    InteractionMode='2D',
    CameraPosition=[0.3287457302970985, -0.006403099043362316, -2.0634559425270167],
    CameraFocalPoint=[0.3287457302970985, -0.006403099043362316, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4271791837564262,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.32847030385409665, 0.005467807499443569, 2.1729469592427817],
    CameraFocalPoint=[0.32847030385409665, 0.005467807499443569, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4291343228097266,
)

# create a new 'Contour'
contour1 = Contour(registrationName='Contour1', Input=axisAlignedReflectionFilter1)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.32847030385409665, 0.005467807499443569, 2.1729469592427817],
    CameraFocalPoint=[0.32847030385409665, 0.005467807499443569, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4291343228097266,
)

# find source
aircraftvtp = FindSource('aircraft.vtp')

# Properties modified on contour1
contour1.Isosurfaces = [-3.0, -2.75, -2.5, -2.25, -2.0, -1.75, -1.5, -1.25, -1.0, -0.75, -0.5, -0.25, 0.0, 0.25, 0.5, 0.75, 1.0]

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
    CameraPosition=[0.32847030385409665, 0.005467807499443569, 2.1729469592427817],
    CameraFocalPoint=[0.32847030385409665, 0.005467807499443569, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4291343228097266,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.32847030385409665, 0.005467807499443569, 2.1729469592427817],
    CameraFocalPoint=[0.32847030385409665, 0.005467807499443569, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4291343228097266,
)

# turn off scalar coloring
ColorBy(contour1Display, None)

# Hide the scalar bar for this color map if no visible data is colored by it.
HideScalarBarIfNotNeeded(cpLUT, renderView1)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.32847030385409665, 0.005467807499443569, 2.1729469592427817],
    CameraFocalPoint=[0.32847030385409665, 0.005467807499443569, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4291343228097266,
)

# set active source
SetActiveSource(axisAlignedReflectionFilter1)

# show data in view
axisAlignedReflectionFilter1Display = Show(axisAlignedReflectionFilter1, renderView1, 'GeometryRepresentation')

# show color bar/color legend
axisAlignedReflectionFilter1Display.SetScalarBarVisibility(renderView1, True)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    InteractionMode='2D',
    CameraPosition=[0.3287457302970985, -0.006403099043362316, -2.0634559425270167],
    CameraFocalPoint=[0.3287457302970985, -0.006403099043362316, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4271791837564262,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.32847030385409665, 0.005467807499443569, 2.1729469592427817],
    CameraFocalPoint=[0.32847030385409665, 0.005467807499443569, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4291343228097266,
)

# Properties modified on axisAlignedReflectionFilter1Display
axisAlignedReflectionFilter1Display.LineWidth = 0.5

# set active source
SetActiveSource(axisAlignedReflectionFilter1)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.32847030385409665, 0.005467807499443569, 2.1729469592427817],
    CameraFocalPoint=[0.32847030385409665, 0.005467807499443569, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4291343228097266,
)

# Properties modified on axisAlignedReflectionFilter1Display
axisAlignedReflectionFilter1Display.LineWidth = 1.0
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.32847030385409665, 0.005467807499443569, 2.1729469592427817],
    CameraFocalPoint=[0.32847030385409665, 0.005467807499443569, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4291343228097266,
)

# Properties modified on axisAlignedReflectionFilter1Display
axisAlignedReflectionFilter1Display.LineWidth = 2.0
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.32847030385409665, 0.005467807499443569, 2.1729469592427817],
    CameraFocalPoint=[0.32847030385409665, 0.005467807499443569, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4291343228097266,
)

# Properties modified on axisAlignedReflectionFilter1Display
axisAlignedReflectionFilter1Display.LineWidth = 5.0
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.32847030385409665, 0.005467807499443569, 2.1729469592427817],
    CameraFocalPoint=[0.32847030385409665, 0.005467807499443569, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4291343228097266,
)

# Properties modified on axisAlignedReflectionFilter1Display
axisAlignedReflectionFilter1Display.LineWidth = 1.0
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.32847030385409665, 0.005467807499443569, 2.1729469592427817],
    CameraFocalPoint=[0.32847030385409665, 0.005467807499443569, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4291343228097266,
)

# Properties modified on axisAlignedReflectionFilter1Display
axisAlignedReflectionFilter1Display.Ambient = 1.0
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.32847030385409665, 0.005467807499443569, 2.1729469592427817],
    CameraFocalPoint=[0.32847030385409665, 0.005467807499443569, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4291343228097266,
)

# Properties modified on axisAlignedReflectionFilter1Display
axisAlignedReflectionFilter1Display.Ambient = 0.0
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.32847030385409665, 0.005467807499443569, 2.1729469592427817],
    CameraFocalPoint=[0.32847030385409665, 0.005467807499443569, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4291343228097266,
)

# set active source
SetActiveSource(contour1)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.32847030385409665, 0.005467807499443569, 2.1729469592427817],
    CameraFocalPoint=[0.32847030385409665, 0.005467807499443569, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4291343228097266,
)

# Properties modified on contour1Display
contour1Display.Ambient = 1.0
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.32847030385409665, 0.005467807499443569, 2.1729469592427817],
    CameraFocalPoint=[0.32847030385409665, 0.005467807499443569, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4291343228097266,
)

# Properties modified on contour1Display
contour1Display.Ambient = 0.0
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.32847030385409665, 0.005467807499443569, 2.1729469592427817],
    CameraFocalPoint=[0.32847030385409665, 0.005467807499443569, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4291343228097266,
)

# Properties modified on contour1Display
contour1Display.Luminosity = 100.0
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.32847030385409665, 0.005467807499443569, 2.1729469592427817],
    CameraFocalPoint=[0.32847030385409665, 0.005467807499443569, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4291343228097266,
)

# Properties modified on contour1Display
contour1Display.Luminosity = 0.0
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.32847030385409665, 0.005467807499443569, 2.1729469592427817],
    CameraFocalPoint=[0.32847030385409665, 0.005467807499443569, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4291343228097266,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.32847030385409665, 0.005467807499443569, 2.1729469592427817],
    CameraFocalPoint=[0.32847030385409665, 0.005467807499443569, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4291343228097266,
)

# Properties modified on contour1Display
contour1Display.Opacity = 0.5
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.32847030385409665, 0.005467807499443569, 2.1729469592427817],
    CameraFocalPoint=[0.32847030385409665, 0.005467807499443569, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4291343228097266,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.32847030385409665, 0.005467807499443569, 2.1729469592427817],
    CameraFocalPoint=[0.32847030385409665, 0.005467807499443569, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4291343228097266,
)

# set active view
SetActiveView(renderView2)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    InteractionMode='2D',
    CameraPosition=[0.3287457302970985, -0.006403099043362316, -2.0634559425270167],
    CameraFocalPoint=[0.3287457302970985, -0.006403099043362316, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4271791837564262,
)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    InteractionMode='2D',
    CameraPosition=[0.3287457302970985, -0.006403099043362316, -2.0634559425270167],
    CameraFocalPoint=[0.3287457302970985, -0.006403099043362316, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4271791837564262,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.32847030385409665, 0.005467807499443569, 2.1729469592427817],
    CameraFocalPoint=[0.32847030385409665, 0.005467807499443569, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4291343228097266,
)

# set active source
SetActiveSource(contour1)

# show data in view
contour1Display_1 = Show(contour1, renderView2, 'GeometryRepresentation')

# trace defaults for the display properties.
contour1Display_1.Representation = 'Surface'

# show color bar/color legend
contour1Display_1.SetScalarBarVisibility(renderView2, True)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    InteractionMode='2D',
    CameraPosition=[0.3287457302970985, -0.006403099043362316, -2.0634559425270167],
    CameraFocalPoint=[0.3287457302970985, -0.006403099043362316, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4271791837564262,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.32847030385409665, 0.005467807499443569, 2.1729469592427817],
    CameraFocalPoint=[0.32847030385409665, 0.005467807499443569, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4291343228097266,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.32847030385409665, 0.005467807499443569, 2.1729469592427817],
    CameraFocalPoint=[0.32847030385409665, 0.005467807499443569, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4291343228097266,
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
    InteractionMode='2D',
    CameraPosition=[0.32847030385409665, 0.005467807499443569, 2.1729469592427817],
    CameraFocalPoint=[0.32847030385409665, 0.005467807499443569, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4291343228097266,
)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    InteractionMode='2D',
    CameraPosition=[0.3287457302970985, -0.006403099043362316, -2.0634559425270167],
    CameraFocalPoint=[0.3287457302970985, -0.006403099043362316, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4271791837564262,
)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    InteractionMode='2D',
    CameraPosition=[0.3287457302970985, -0.006403099043362316, -2.0634559425270167],
    CameraFocalPoint=[0.3287457302970985, -0.006403099043362316, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4271791837564262,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='2D',
    CameraPosition=[0.32847030385409665, 0.005467807499443569, 2.1729469592427817],
    CameraFocalPoint=[0.32847030385409665, 0.005467807499443569, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4291343228097266,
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
    CameraPosition=[0.32847030385409665, 0.005467807499443569, 2.1729469592427817],
    CameraFocalPoint=[0.32847030385409665, 0.005467807499443569, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4291343228097266,
)

# current camera placement for renderView2
renderView2.Set(
    InteractionMode='2D',
    CameraPosition=[0.3287457302970985, -0.006403099043362316, -2.0634559425270167],
    CameraFocalPoint=[0.3287457302970985, -0.006403099043362316, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4271791837564262,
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