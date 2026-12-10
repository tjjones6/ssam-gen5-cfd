# trace generated using paraview version 6.0.0
#import paraview
#paraview.compatibility.major = 6
#paraview.compatibility.minor = 0

#### import the simple module from the paraview
from paraview.simple import *
#### disable automatic camera reset on 'Show'
paraview.simple._DisableFirstRenderCameraReset()

# find view
renderView2 = FindViewOrCreate('RenderView2', viewtype='RenderView')
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    InteractionMode='2D',
    CameraPosition=[0.3287457302970985, -0.006403099043362316, -2.0634559425270167],
    CameraFocalPoint=[0.3287457302970985, -0.006403099043362316, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4271791837564262,
)

# get active view
renderView1 = GetActiveViewOrCreate('RenderView')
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
axisAlignedReflectionFilter1 = FindSource('AxisAlignedReflectionFilter1')

# set active source
SetActiveSource(axisAlignedReflectionFilter1)

# get color transfer function/color map for 'Cp'
cpLUT = GetColorTransferFunction('Cp')

# get opacity transfer function/opacity map for 'Cp'
cpPWF = GetOpacityTransferFunction('Cp')

# get 2D transfer function for 'Cp'
cpTF2D = GetTransferFunction2D('Cp')

# get display properties
axisAlignedReflectionFilter1Display = GetRepresentation(axisAlignedReflectionFilter1, view=renderView1)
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

# set scalar coloring
ColorBy(axisAlignedReflectionFilter1Display, ('CELLS', 'yPlus'))

# Hide the scalar bar for this color map if no visible data is colored by it.
HideScalarBarIfNotNeeded(cpLUT, renderView1)

# rescale color and/or opacity maps used to include current data range
axisAlignedReflectionFilter1Display.RescaleTransferFunctionToDataRange(True, False)

# show color bar/color legend
axisAlignedReflectionFilter1Display.SetScalarBarVisibility(renderView1, True)

# get color transfer function/color map for 'yPlus'
yPlusLUT = GetColorTransferFunction('yPlus')

# get opacity transfer function/opacity map for 'yPlus'
yPlusPWF = GetOpacityTransferFunction('yPlus')

# get 2D transfer function for 'yPlus'
yPlusTF2D = GetTransferFunction2D('yPlus')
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

# get display properties
axisAlignedReflectionFilter1Display_1 = GetRepresentation(axisAlignedReflectionFilter1, view=renderView2)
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

# set scalar coloring
ColorBy(axisAlignedReflectionFilter1Display_1, ('CELLS', 'yPlus'))

# Hide the scalar bar for this color map if no visible data is colored by it.
HideScalarBarIfNotNeeded(cpLUT, renderView2)

# rescale color and/or opacity maps used to include current data range
axisAlignedReflectionFilter1Display_1.RescaleTransferFunctionToDataRange(True, False)

# show color bar/color legend
axisAlignedReflectionFilter1Display_1.SetScalarBarVisibility(renderView2, True)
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

# find source
contour1 = FindSource('Contour1')

# set active source
SetActiveSource(contour1)

# get display properties
contour1Display = GetRepresentation(contour1, view=renderView2)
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

# hide data in view
Hide(contour1, renderView2)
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

# get display properties
contour1Display_1 = GetRepresentation(contour1, view=renderView1)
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

# hide data in view
Hide(contour1, renderView1)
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
SetActiveSource(axisAlignedReflectionFilter1)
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

# Apply a preset using its name. Note this may not work as expected when presets have duplicate names.
yPlusLUT.ApplyPreset('Viridis (matplotlib)', True)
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

# Properties modified on yPlusLUT
yPlusLUT.UseAboveRangeColor = 1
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

# Properties modified on yPlusLUT
yPlusLUT.AboveRangeColor = [1.0, 0.0, 0.0]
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

# current camera placement for renderView2
renderView2.Set(
    InteractionMode='2D',
    CameraPosition=[0.3287457302970985, -0.006403099043362316, -2.0634559425270167],
    CameraFocalPoint=[0.3287457302970985, -0.006403099043362316, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4271791837564262,
)

# get color legend/bar for yPlusLUT in view renderView1
yPlusLUTColorBar = GetScalarBar(yPlusLUT, renderView1)

# Properties modified on yPlusLUTColorBar
yPlusLUTColorBar.Set(
    AutoOrient=0,
    Orientation='Horizontal',
    WindowLocation='Lower Center',
    Title='Nondimensional Wall Distance (y+)',
    HorizontalTitle=1,
    TitleColor=[0.0, 0.0, 0.0],
    LabelColor=[0.0, 0.0, 0.0],
    ScalarBarLength=0.75,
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
    CameraPosition=[0.32771014439708296, -0.006403099043362316, -2.0634559425270167],
    CameraFocalPoint=[0.32771014439708296, -0.006403099043362316, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4271791837564262,
)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    InteractionMode='2D',
    CameraPosition=[0.32771014439708296, -0.006403099043362316, -2.0634559425270167],
    CameraFocalPoint=[0.32771014439708296, -0.006403099043362316, 0.0547455083578825],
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

# current camera placement for renderView2
renderView2.Set(
    InteractionMode='2D',
    CameraPosition=[0.32771014439708296, -0.006403099043362316, -2.0634559425270167],
    CameraFocalPoint=[0.32771014439708296, -0.006403099043362316, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4271791837564262,
)

# get color legend/bar for yPlusLUT in view renderView2
yPlusLUTColorBar_1 = GetScalarBar(yPlusLUT, renderView2)

# Properties modified on yPlusLUTColorBar_1
yPlusLUTColorBar_1.Set(
    Title='Nondimensional Wall Distance (y+)',
    HorizontalTitle=1,
    TitleColor=[0.0, 0.0, 0.0],
    LabelColor=[0.0, 0.0, 0.0],
    ScalarBarLength=0.75,
)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    InteractionMode='2D',
    CameraPosition=[0.32771014439708296, -0.006403099043362316, -2.0634559425270167],
    CameraFocalPoint=[0.32771014439708296, -0.006403099043362316, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4271791837564262,
)

# Properties modified on yPlusLUTColorBar_1
yPlusLUTColorBar_1.Set(
    AutoOrient=0,
    Orientation='Horizontal',
    WindowLocation='Lower Center',
)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    InteractionMode='2D',
    CameraPosition=[0.32771014439708296, -0.006403099043362316, -2.0634559425270167],
    CameraFocalPoint=[0.32771014439708296, -0.006403099043362316, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4271791837564262,
)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    InteractionMode='2D',
    CameraPosition=[0.32771014439708296, -0.006403099043362316, -2.0634559425270167],
    CameraFocalPoint=[0.32771014439708296, -0.006403099043362316, 0.0547455083578825],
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
    CameraPosition=[0.32771014439708296, -0.006403099043362316, -2.0634559425270167],
    CameraFocalPoint=[0.32771014439708296, -0.006403099043362316, 0.0547455083578825],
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

# current camera placement for renderView2
renderView2.Set(
    InteractionMode='2D',
    CameraPosition=[0.32771014439708296, -0.006403099043362316, -2.0634559425270167],
    CameraFocalPoint=[0.32771014439708296, -0.006403099043362316, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4271791837564262,
)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    InteractionMode='2D',
    CameraPosition=[0.32771014439708296, -0.006403099043362316, -2.0634559425270167],
    CameraFocalPoint=[0.32771014439708296, -0.006403099043362316, 0.0547455083578825],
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
yPlusLUT.RescaleTransferFunction(0.0, 30.0)

# Rescale transfer function
yPlusPWF.RescaleTransferFunction(0.0, 30.0)

# Rescale 2D transfer function
yPlusTF2D.RescaleTransferFunction(0.0, 30.0, 0.0, 1.0)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    InteractionMode='2D',
    CameraPosition=[0.32771014439708296, -0.006403099043362316, -2.0634559425270167],
    CameraFocalPoint=[0.32771014439708296, -0.006403099043362316, 0.0547455083578825],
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

# current camera placement for renderView2
renderView2.Set(
    InteractionMode='2D',
    CameraPosition=[0.32771014439708296, -0.006403099043362316, -2.0634559425270167],
    CameraFocalPoint=[0.32771014439708296, -0.006403099043362316, 0.0547455083578825],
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
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    InteractionMode='2D',
    CameraPosition=[0.32771014439708296, -0.006403099043362316, -2.0634559425270167],
    CameraFocalPoint=[0.32771014439708296, -0.006403099043362316, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4271791837564262,
)

# Apply a preset using its name. Note this may not work as expected when presets have duplicate names.
yPlusLUT.ApplyPreset('Turbo', True)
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
    CameraPosition=[0.32771014439708296, -0.006403099043362316, -2.0634559425270167],
    CameraFocalPoint=[0.32771014439708296, -0.006403099043362316, 0.0547455083578825],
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

# Apply a preset using its name. Note this may not work as expected when presets have duplicate names.
yPlusLUT.ApplyPreset('Black-Body Radiation', True)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    InteractionMode='2D',
    CameraPosition=[0.32771014439708296, -0.006403099043362316, -2.0634559425270167],
    CameraFocalPoint=[0.32771014439708296, -0.006403099043362316, 0.0547455083578825],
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

# Apply a preset using its name. Note this may not work as expected when presets have duplicate names.
yPlusLUT.ApplyPreset('Rainbow Uniform', True)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    InteractionMode='2D',
    CameraPosition=[0.32771014439708296, -0.006403099043362316, -2.0634559425270167],
    CameraFocalPoint=[0.32771014439708296, -0.006403099043362316, 0.0547455083578825],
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

# Properties modified on yPlusLUT
yPlusLUT.AboveRangeColor = [0.6666666865348816, 0.3333333432674408, 1.0]
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    InteractionMode='2D',
    CameraPosition=[0.32771014439708296, -0.006403099043362316, -2.0634559425270167],
    CameraFocalPoint=[0.32771014439708296, -0.006403099043362316, 0.0547455083578825],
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

# current camera placement for renderView2
renderView2.Set(
    InteractionMode='2D',
    CameraPosition=[0.32771014439708296, -0.006403099043362316, -2.0634559425270167],
    CameraFocalPoint=[0.32771014439708296, -0.006403099043362316, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4271791837564262,
)

# Properties modified on yPlusLUT
yPlusLUT.AboveRangeColor = [0.3333333432674408, 0.0, 1.0]
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    InteractionMode='2D',
    CameraPosition=[0.32771014439708296, -0.006403099043362316, -2.0634559425270167],
    CameraFocalPoint=[0.32771014439708296, -0.006403099043362316, 0.0547455083578825],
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

# current camera placement for renderView2
renderView2.Set(
    InteractionMode='2D',
    CameraPosition=[0.32771014439708296, -0.006403099043362316, -2.0634559425270167],
    CameraFocalPoint=[0.32771014439708296, -0.006403099043362316, 0.0547455083578825],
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

# current camera placement for renderView2
renderView2.Set(
    InteractionMode='2D',
    CameraPosition=[0.32771014439708296, -0.006403099043362316, -2.0634559425270167],
    CameraFocalPoint=[0.32771014439708296, -0.006403099043362316, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4271791837564262,
)

# Apply a preset using its name. Note this may not work as expected when presets have duplicate names.
yPlusLUT.ApplyPreset('Turbo', True)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    InteractionMode='2D',
    CameraPosition=[0.32771014439708296, -0.006403099043362316, -2.0634559425270167],
    CameraFocalPoint=[0.32771014439708296, -0.006403099043362316, 0.0547455083578825],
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

# Apply a preset using its name. Note this may not work as expected when presets have duplicate names.
yPlusLUT.ApplyPreset('Viridis (matplotlib)', True)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    InteractionMode='2D',
    CameraPosition=[0.32771014439708296, -0.006403099043362316, -2.0634559425270167],
    CameraFocalPoint=[0.32771014439708296, -0.006403099043362316, 0.0547455083578825],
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

# current camera placement for renderView2
renderView2.Set(
    InteractionMode='2D',
    CameraPosition=[0.32771014439708296, -0.006403099043362316, -2.0634559425270167],
    CameraFocalPoint=[0.32771014439708296, -0.006403099043362316, 0.0547455083578825],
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

# Properties modified on yPlusLUT
yPlusLUT.AboveRangeColor = [1.0, 0.0, 0.0]
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    InteractionMode='2D',
    CameraPosition=[0.32771014439708296, -0.006403099043362316, -2.0634559425270167],
    CameraFocalPoint=[0.32771014439708296, -0.006403099043362316, 0.0547455083578825],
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

# current camera placement for renderView2
renderView2.Set(
    InteractionMode='2D',
    CameraPosition=[0.32771014439708296, -0.006403099043362316, -2.0634559425270167],
    CameraFocalPoint=[0.32771014439708296, -0.006403099043362316, 0.0547455083578825],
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

# current camera placement for renderView2
renderView2.Set(
    InteractionMode='2D',
    CameraPosition=[0.32771014439708296, -0.006403099043362316, -2.0634559425270167],
    CameraFocalPoint=[0.32771014439708296, -0.006403099043362316, 0.0547455083578825],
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

# current camera placement for renderView2
renderView2.Set(
    InteractionMode='2D',
    CameraPosition=[0.32771014439708296, -0.006403099043362316, -2.0634559425270167],
    CameraFocalPoint=[0.32771014439708296, -0.006403099043362316, 0.0547455083578825],
    CameraViewUp=[1.0, 0.0, 0.0],
    CameraParallelScale=0.4271791837564262,
)
# Adjust camera

# current camera placement for renderView2
renderView2.Set(
    InteractionMode='2D',
    CameraPosition=[0.32771014439708296, -0.006403099043362316, -2.0634559425270167],
    CameraFocalPoint=[0.32771014439708296, -0.006403099043362316, 0.0547455083578825],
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

# get layout
layout1 = GetLayout()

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
    CameraPosition=[0.32771014439708296, -0.006403099043362316, -2.0634559425270167],
    CameraFocalPoint=[0.32771014439708296, -0.006403099043362316, 0.0547455083578825],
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