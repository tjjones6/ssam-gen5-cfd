# trace generated using paraview version 6.0.0
#import paraview
#paraview.compatibility.major = 6
#paraview.compatibility.minor = 0

#### import the simple module from the paraview
from paraview.simple import *
#### disable automatic camera reset on 'Show'
paraview.simple._DisableFirstRenderCameraReset()

# find source
aircraftvtp = FindSource('aircraft.vtp')

# create a new 'Axis-Aligned Reflection Filter'
axisAlignedReflectionFilter1 = AxisAlignedReflectionFilter(registrationName='AxisAlignedReflectionFilter1', Input=aircraftvtp)

# get active view
renderView1 = GetActiveViewOrCreate('RenderView')
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[0.37482181191444397, 0.13378019630908966, 1.6271730969705493],
    CameraFocalPoint=[0.37482181191444397, 0.13378019630908966, 0.0547455083578825],
    CameraParallelScale=0.40697420697758974,
)

# toggle interactive widget visibility (only when running from the GUI)
HideInteractiveWidgets(proxy=axisAlignedReflectionFilter1.ReflectionPlane)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[0.37482181191444397, 0.13378019630908966, 1.6271730969705493],
    CameraFocalPoint=[0.37482181191444397, 0.13378019630908966, 0.0547455083578825],
    CameraParallelScale=0.40697420697758974,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[0.37482181191444397, 0.13378019630908966, 1.6271730969705493],
    CameraFocalPoint=[0.37482181191444397, 0.13378019630908966, 0.0547455083578825],
    CameraParallelScale=0.40697420697758974,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[0.37482181191444397, 0.13378019630908966, 1.6271730969705493],
    CameraFocalPoint=[0.37482181191444397, 0.13378019630908966, 0.0547455083578825],
    CameraParallelScale=0.40697420697758974,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[0.37482181191444397, 0.13378019630908966, 1.6271730969705493],
    CameraFocalPoint=[0.37482181191444397, 0.13378019630908966, 0.0547455083578825],
    CameraParallelScale=0.40697420697758974,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[0.37482181191444397, 0.13378019630908966, 1.6271730969705493],
    CameraFocalPoint=[0.37482181191444397, 0.13378019630908966, 0.0547455083578825],
    CameraParallelScale=0.40697420697758974,
)

# Properties modified on axisAlignedReflectionFilter1.ReflectionPlane
axisAlignedReflectionFilter1.ReflectionPlane.Set(
    Origin=[0.0, 0.0, 0.0],
    Normal=[0.0, 1.0, 0.0],
)

# show data in view
axisAlignedReflectionFilter1Display = Show(axisAlignedReflectionFilter1, renderView1, 'GeometryRepresentation')

# trace defaults for the display properties.
axisAlignedReflectionFilter1Display.Representation = 'Surface'

# hide data in view
Hide(aircraftvtp, renderView1)

# update the view to ensure updated data information
renderView1.Update()

# set scalar coloring
ColorBy(axisAlignedReflectionFilter1Display, ('FIELD', 'vtkBlockColors'))

# show color bar/color legend
axisAlignedReflectionFilter1Display.SetScalarBarVisibility(renderView1, True)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[0.37482181191444397, 0.13378019630908966, 1.6271730969705493],
    CameraFocalPoint=[0.37482181191444397, 0.13378019630908966, 0.0547455083578825],
    CameraParallelScale=0.40697420697758974,
)

# get color transfer function/color map for 'vtkBlockColors'
vtkBlockColorsLUT = GetColorTransferFunction('vtkBlockColors')

# get opacity transfer function/opacity map for 'vtkBlockColors'
vtkBlockColorsPWF = GetOpacityTransferFunction('vtkBlockColors')

# get 2D transfer function for 'vtkBlockColors'
vtkBlockColorsTF2D = GetTransferFunction2D('vtkBlockColors')
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[0.37482181191444397, 0.13378019630908966, 1.6271730969705493],
    CameraFocalPoint=[0.37482181191444397, 0.13378019630908966, 0.0547455083578825],
    CameraParallelScale=0.40697420697758974,
)

# turn off scalar coloring
ColorBy(axisAlignedReflectionFilter1Display, None)

# Hide the scalar bar for this color map if no visible data is colored by it.
HideScalarBarIfNotNeeded(vtkBlockColorsLUT, renderView1)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[0.37482181191444397, 0.13378019630908966, 1.6271730969705493],
    CameraFocalPoint=[0.37482181191444397, 0.13378019630908966, 0.0547455083578825],
    CameraParallelScale=0.40697420697758974,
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
layout1.SetSize(1408, 825)

#-----------------------------------
# saving camera placements for views

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[0.37482181191444397, 0.13378019630908966, 1.6271730969705493],
    CameraFocalPoint=[0.37482181191444397, 0.13378019630908966, 0.0547455083578825],
    CameraParallelScale=0.40697420697758974,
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