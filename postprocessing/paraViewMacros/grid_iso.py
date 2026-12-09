# trace generated using paraview version 6.0.0
#import paraview
#paraview.compatibility.major = 6
#paraview.compatibility.minor = 0

#### import the simple module from the paraview
from paraview.simple import *
#### disable automatic camera reset on 'Show'
paraview.simple._DisableFirstRenderCameraReset()

# get active view
renderView1 = GetActiveViewOrCreate('RenderView')
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[0.375, 5.625, 66.17473170577371],
    CameraFocalPoint=[0.375, 5.625, 0.0],
    CameraParallelScale=17.127280870003855,
)

# get active source.
a05_2000vtm = GetActiveSource()

# get display properties
a05_2000vtmDisplay = GetRepresentation(a05_2000vtm, view=renderView1)

# turn off scalar coloring
ColorBy(a05_2000vtmDisplay, None)

# get color transfer function/color map for 'vtkBlockColors'
vtkBlockColorsLUT = GetColorTransferFunction('vtkBlockColors')
vtkBlockColorsLUT.Set(
    InterpretValuesAsCategories=1,
    AnnotationsInitialized=1,
    Annotations=['0', '0', '1', '1', '2', '2', '3', '3', '4', '4', '5', '5', '6', '6', '7', '7', '8', '8', '9', '9', '10', '10', '11', '11'],
    ActiveAnnotatedValues=['0', '1', '2', '3', '4', '5', '6', '7'],
    IndexedColors=[1.0, 1.0, 1.0, 1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0, 1.0, 1.0, 0.0, 1.0, 0.0, 1.0, 0.0, 1.0, 1.0, 0.63, 0.63, 1.0, 0.67, 0.5, 0.33, 1.0, 0.5, 0.75, 0.53, 0.35, 0.7, 1.0, 0.75, 0.5],
)

# Hide the scalar bar for this color map if no visible data is colored by it.
HideScalarBarIfNotNeeded(vtkBlockColorsLUT, renderView1)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[0.375, 5.625, 66.17473170577371],
    CameraFocalPoint=[0.375, 5.625, 0.0],
    CameraParallelScale=17.127280870003855,
)

# change representation type
a05_2000vtmDisplay.SetRepresentationType('Surface With Edges')
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[0.375, 5.625, 66.17473170577371],
    CameraFocalPoint=[0.375, 5.625, 0.0],
    CameraParallelScale=17.127280870003855,
)

# Properties modified on a05_2000vtmDisplay
a05_2000vtmDisplay.Ambient = 1.0
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[0.375, 5.625, 66.17473170577371],
    CameraFocalPoint=[0.375, 5.625, 0.0],
    CameraParallelScale=17.127280870003855,
)

# Properties modified on a05_2000vtmDisplay
a05_2000vtmDisplay.Ambient = 0.53
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[0.375, 5.625, 66.17473170577371],
    CameraFocalPoint=[0.375, 5.625, 0.0],
    CameraParallelScale=17.127280870003855,
)

# Properties modified on a05_2000vtmDisplay
a05_2000vtmDisplay.Ambient = 0.25
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[0.375, 5.625, 66.17473170577371],
    CameraFocalPoint=[0.375, 5.625, 0.0],
    CameraParallelScale=17.127280870003855,
)

# Properties modified on a05_2000vtmDisplay
a05_2000vtmDisplay.EdgeColor = [0.0, 0.0, 0.0]
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[0.375, 5.625, 66.17473170577371],
    CameraFocalPoint=[0.375, 5.625, 0.0],
    CameraParallelScale=17.127280870003855,
)

# Properties modified on renderView1
renderView1.OrientationAxesLabelColor = [0.0, 0.0, 0.0]

# get the material library
materialLibrary1 = GetMaterialLibrary()
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[0.375, 5.625, 66.17473170577371],
    CameraFocalPoint=[0.375, 5.625, 0.0],
    CameraParallelScale=17.127280870003855,
)

# Properties modified on renderView1
renderView1.OrientationAxesOutlineColor = [0.0, 0.0, 0.0]
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[0.375, 5.625, 66.17473170577371],
    CameraFocalPoint=[0.375, 5.625, 0.0],
    CameraParallelScale=17.127280870003855,
)

# create a new 'Slice'
slice1 = Slice(registrationName='Slice1', Input=a05_2000vtm)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[0.375, 5.625, 66.17473170577371],
    CameraFocalPoint=[0.375, 5.625, 0.0],
    CameraParallelScale=17.127280870003855,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[0.375, 5.625, 66.17473170577371],
    CameraFocalPoint=[0.375, 5.625, 0.0],
    CameraParallelScale=17.127280870003855,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[0.375, 5.625, 66.17473170577371],
    CameraFocalPoint=[0.375, 5.625, 0.0],
    CameraParallelScale=17.127280870003855,
)

# toggle interactive widget visibility (only when running from the GUI)
HideInteractiveWidgets(proxy=slice1.SliceType)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[0.375, 5.625, 66.17473170577371],
    CameraFocalPoint=[0.375, 5.625, 0.0],
    CameraParallelScale=17.127280870003855,
)

# Properties modified on slice1.SliceType
slice1.SliceType.Origin = [0.575, 0.0, 0.0]

# show data in view
slice1Display = Show(slice1, renderView1, 'GeometryRepresentation')

# trace defaults for the display properties.
slice1Display.Representation = 'Surface'

# hide data in view
Hide(a05_2000vtm, renderView1)

# update the view to ensure updated data information
renderView1.Update()

# set scalar coloring
ColorBy(slice1Display, ('FIELD', 'vtkBlockColors'))

# show color bar/color legend
slice1Display.SetScalarBarVisibility(renderView1, True)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[0.375, 5.625, 66.17473170577371],
    CameraFocalPoint=[0.375, 5.625, 0.0],
    CameraParallelScale=17.127280870003855,
)

# get opacity transfer function/opacity map for 'vtkBlockColors'
vtkBlockColorsPWF = GetOpacityTransferFunction('vtkBlockColors')

# get 2D transfer function for 'vtkBlockColors'
vtkBlockColorsTF2D = GetTransferFunction2D('vtkBlockColors')
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[0.375, 5.625, 66.17473170577371],
    CameraFocalPoint=[0.375, 5.625, 0.0],
    CameraParallelScale=17.127280870003855,
)

# set active source
SetActiveSource(a05_2000vtm)

# show data in view
a05_2000vtmDisplay = Show(a05_2000vtm, renderView1, 'GeometryRepresentation')

# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[0.375, 5.625, 66.17473170577371],
    CameraFocalPoint=[0.375, 5.625, 0.0],
    CameraParallelScale=17.127280870003855,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[0.375, 5.625, 66.17473170577371],
    CameraFocalPoint=[0.375, 5.625, 0.0],
    CameraParallelScale=17.127280870003855,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[0.375, 5.625, 66.17473170577371],
    CameraFocalPoint=[0.375, 5.625, 0.0],
    CameraParallelScale=17.127280870003855,
)

# set active source
SetActiveSource(slice1)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[0.375, 5.625, 66.17473170577371],
    CameraFocalPoint=[0.375, 5.625, 0.0],
    CameraParallelScale=17.127280870003855,
)

# turn off scalar coloring
ColorBy(slice1Display, None)

# Hide the scalar bar for this color map if no visible data is colored by it.
HideScalarBarIfNotNeeded(vtkBlockColorsLUT, renderView1)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[0.375, 5.625, 66.17473170577371],
    CameraFocalPoint=[0.375, 5.625, 0.0],
    CameraParallelScale=17.127280870003855,
)

# change representation type
slice1Display.SetRepresentationType('Surface With Edges')
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[0.375, 5.625, 66.17473170577371],
    CameraFocalPoint=[0.375, 5.625, 0.0],
    CameraParallelScale=17.127280870003855,
)

# Properties modified on slice1Display
slice1Display.Ambient = 0.25
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[0.375, 5.625, 66.17473170577371],
    CameraFocalPoint=[0.375, 5.625, 0.0],
    CameraParallelScale=17.127280870003855,
)

# Properties modified on slice1Display
slice1Display.EdgeColor = [0.0, 0.0, 0.0]
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[0.375, 5.625, 66.17473170577371],
    CameraFocalPoint=[0.375, 5.625, 0.0],
    CameraParallelScale=17.127280870003855,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-3.42290672694302, -59.510147439341345, 11.049144260069648],
    CameraFocalPoint=[0.375, 5.625, 0.0],
    CameraViewUp=[-0.031233479417934033, 0.1689332606653495, 0.9851324901780586],
    CameraParallelScale=17.127280870003855,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-20.82627404211803, -53.02819685773557, 22.122468074106408],
    CameraFocalPoint=[0.375, 5.625, 0.0],
    CameraViewUp=[0.13182474187729712, 0.3077564808489419, 0.9422888017611474],
    CameraParallelScale=17.127280870003855,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-9.476179762738033, -21.628229440691243, 10.279212907701439],
    CameraFocalPoint=[11.725094279380004, 37.02496741704433, -11.843255166404973],
    CameraViewUp=[0.13182474187729712, 0.3077564808489419, 0.9422888017611474],
    CameraParallelScale=17.127280870003855,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-5.213885563622374, -24.694937024043888, 6.23327481760758],
    CameraFocalPoint=[15.987388478495664, 33.95825983369169, -15.889193256498832],
    CameraViewUp=[0.13182474187729712, 0.3077564808489419, 0.9422888017611474],
    CameraParallelScale=17.127280870003855,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-2.7402070362525306, -17.851520286901305, 3.6521151128356593],
    CameraFocalPoint=[18.461067005865505, 40.801676570834275, -18.470352961270752],
    CameraViewUp=[0.13182474187729712, 0.3077564808489419, 0.9422888017611474],
    CameraParallelScale=17.127280870003855,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-4.9374098768870915, -16.342881047157313, 5.5462534442909615],
    CameraFocalPoint=[16.26386416523094, 42.310315810578246, -16.576214629815453],
    CameraViewUp=[0.13182474187729712, 0.3077564808489419, 0.9422888017611474],
    CameraParallelScale=17.127280870003855,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.9608393618659121, -5.341722684086449, 1.3969011889394043],
    CameraFocalPoint=[20.24043468025214, 53.31147417364912, -20.725566885167012],
    CameraViewUp=[0.13182474187729712, 0.3077564808489419, 0.9422888017611474],
    CameraParallelScale=17.127280870003855,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-1.736275763896115, -4.87881237158672, 1.881066427148117],
    CameraFocalPoint=[19.464998278221945, 53.77438448614887, -20.2414016469583],
    CameraViewUp=[0.13182474187729712, 0.3077564808489419, 0.9422888017611474],
    CameraParallelScale=17.127280870003855,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.4108340187359813, -1.2119857720201883, 0.49803432100476347],
    CameraFocalPoint=[20.790440023382075, 57.44121108571538, -21.62443375310165],
    CameraViewUp=[0.13182474187729712, 0.3077564808489419, 0.9422888017611474],
    CameraParallelScale=17.127280870003855,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[0.39792404757648187, -1.6182314939585705, 0.19603777697447428],
    CameraFocalPoint=[21.599198089694536, 57.03496536377701, -21.92643029713195],
    CameraViewUp=[0.13182474187729712, 0.3077564808489419, 0.9422888017611474],
    CameraParallelScale=17.127280870003855,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.16472622993606117, -1.3417414423711385, 0.389873414443963],
    CameraFocalPoint=[21.036547812181983, 57.31145541536444, -21.732594659662468],
    CameraViewUp=[0.13182474187729712, 0.3077564808489419, 0.9422888017611474],
    CameraParallelScale=17.127280870003855,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    InteractionMode='Selection',
    CameraPosition=[-0.16472622993606117, -1.3417414423711385, 0.389873414443963],
    CameraFocalPoint=[21.036547812181983, 57.31145541536444, -21.732594659662468],
    CameraViewUp=[0.13182474187729712, 0.3077564808489419, 0.9422888017611474],
    CameraParallelScale=17.127280870003855,
)

# update center of rotation
renderView1.CenterOfRotation = [0.3192902221814991, 0.0, 0.09054609015147835]
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.16472622993606117, -1.3417414423711385, 0.389873414443963],
    CameraFocalPoint=[21.036547812181983, 57.31145541536444, -21.732594659662468],
    CameraViewUp=[0.13182474187729712, 0.3077564808489419, 0.9422888017611474],
    CameraParallelScale=17.127280870003855,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.933963224787541, 0.5863915433180734, 0.5484102913618228],
    CameraFocalPoint=[52.812255000224596, -24.906927213961243, -28.443482395735863],
    CameraViewUp=[0.40151144621609974, -0.17570805754390345, 0.8988410521730772],
    CameraParallelScale=17.127280870003855,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.9114722299697761, 0.5898578811505699, 0.5870568699892252],
    CameraFocalPoint=[52.83474599504236, -24.903460876128754, -28.404835817108463],
    CameraViewUp=[0.40151144621609974, -0.17570805754390345, 0.8988410521730772],
    CameraParallelScale=17.127280870003855,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.332946220515416, 0.31544698387309045, 0.27498721119804825],
    CameraFocalPoint=[53.41327200449673, -25.17787177340623, -28.716905475899644],
    CameraViewUp=[0.40151144621609974, -0.17570805754390345, 0.8988410521730772],
    CameraParallelScale=17.127280870003855,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.31382142826744025, 0.32783279981676583, 0.2995502747907726],
    CameraFocalPoint=[53.4323967967447, -25.16548595746256, -28.692342412306928],
    CameraViewUp=[0.40151144621609974, -0.17570805754390345, 0.8988410521730772],
    CameraParallelScale=17.127280870003855,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.30323750079865724, 0.327352126240065, 0.31959381063010533],
    CameraFocalPoint=[53.44298072421348, -25.16596663103926, -28.6722988764676],
    CameraViewUp=[0.40151144621609974, -0.17570805754390345, 0.8988410521730772],
    CameraParallelScale=17.127280870003855,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.33680188779718806, 0.3129775030030579, 0.22748134684926202],
    CameraFocalPoint=[57.35362723287617, -24.3115852682684, -20.856645681020066],
    CameraViewUp=[0.29320362308604797, -0.12468367369917774, 0.9478848120537072],
    CameraParallelScale=17.127280870003855,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.32735509026431187, 0.31774489593793176, 0.24776176141621914],
    CameraFocalPoint=[57.36307403040905, -24.30681787533351, -20.83636526645311],
    CameraViewUp=[0.29320362308604797, -0.12468367369917774, 0.9478848120537072],
    CameraParallelScale=17.127280870003855,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.3227367576018369, 0.3281827650403665, 0.24820786147037388],
    CameraFocalPoint=[57.36769236307154, -24.296380006231082, -20.83591916639896],
    CameraViewUp=[0.29320362308604797, -0.12468367369917774, 0.9478848120537072],
    CameraParallelScale=17.127280870003855,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.28584303329974897, 0.3338410610224562, 0.3496284964640849],
    CameraFocalPoint=[53.28984738665538, -24.46125453548595, -29.549263568563873],
    CameraViewUp=[0.4153504908242257, -0.1781909382138794, 0.8920380929705481],
    CameraParallelScale=17.127280870003855,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.2876200709875223, 0.33356886987543843, 0.34666995822388935],
    CameraFocalPoint=[53.28807034896762, -24.461526726632965, -29.552222106804066],
    CameraViewUp=[0.4153504908242257, -0.1781909382138794, 0.8920380929705481],
    CameraParallelScale=17.127280870003855,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.2641245806710186, 0.40413196391545697, 0.29429165269272783],
    CameraFocalPoint=[51.96997112999226, -31.173408117452357, -25.27039735441076],
    CameraViewUp=[0.35982846446545974, -0.15028294157256383, 0.9208357690884552],
    CameraParallelScale=17.127280870003855,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.24570149734256996, 0.4193306645782732, 0.3144967126432074],
    CameraFocalPoint=[50.40310657726795, -32.31676591014479, -26.927774448232938],
    CameraViewUp=[0.3673808013083842, -0.18936605684169264, 0.910588734471407],
    CameraParallelScale=17.127280870003855,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.24671855635181034, 0.41399343569645336, 0.3190193610240811],
    CameraFocalPoint=[50.40208951825873, -32.32210313902662, -26.923251799852064],
    CameraViewUp=[0.3673808013083842, -0.18936605684169264, 0.910588734471407],
    CameraParallelScale=17.127280870003855,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.2461298174896958, 0.4104928049068534, 0.3243205309735785],
    CameraFocalPoint=[50.40267825712085, -32.32560376981623, -26.917950629902567],
    CameraViewUp=[0.3673808013083842, -0.18936605684169264, 0.910588734471407],
    CameraParallelScale=17.127280870003855,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.24431583080684216, 0.4148863972462541, 0.32241346531535653],
    CameraFocalPoint=[50.4044922438037, -32.32121017747682, -26.91985769556079],
    CameraViewUp=[0.3673808013083842, -0.18936605684169264, 0.910588734471407],
    CameraParallelScale=17.127280870003855,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.24431583080684216, 0.4148863972462541, 0.32241346531535653],
    CameraFocalPoint=[50.4044922438037, -32.32121017747682, -26.91985769556079],
    CameraViewUp=[0.3673808013083842, -0.18936605684169264, 0.910588734471407],
    CameraParallelScale=17.127280870003855,
)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.24536403760173375, 0.415426694362479, 0.319815383718754],
    CameraFocalPoint=[50.40344403700881, -32.32066988036059, -26.922455777157392],
    CameraViewUp=[0.3673808013083842, -0.18936605684169264, 0.910588734471407],
    CameraParallelScale=17.127280870003855,
)

# set active source
SetActiveSource(a05_2000vtm)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.24536403760173375, 0.415426694362479, 0.319815383718754],
    CameraFocalPoint=[50.40344403700881, -32.32066988036059, -26.922455777157392],
    CameraViewUp=[0.3673808013083842, -0.18936605684169264, 0.910588734471407],
    CameraParallelScale=17.127280870003855,
)

# Properties modified on a05_2000vtmDisplay
a05_2000vtmDisplay.LineWidth = 0.25
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.24536403760173375, 0.415426694362479, 0.319815383718754],
    CameraFocalPoint=[50.40344403700881, -32.32066988036059, -26.922455777157392],
    CameraViewUp=[0.3673808013083842, -0.18936605684169264, 0.910588734471407],
    CameraParallelScale=17.127280870003855,
)

# set active source
SetActiveSource(slice1)
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.24536403760173375, 0.415426694362479, 0.319815383718754],
    CameraFocalPoint=[50.40344403700881, -32.32066988036059, -26.922455777157392],
    CameraViewUp=[0.3673808013083842, -0.18936605684169264, 0.910588734471407],
    CameraParallelScale=17.127280870003855,
)

# Properties modified on slice1Display
slice1Display.LineWidth = 0.25
# Adjust camera

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[-0.24536403760173375, 0.415426694362479, 0.319815383718754],
    CameraFocalPoint=[50.40344403700881, -32.32066988036059, -26.922455777157392],
    CameraViewUp=[0.3673808013083842, -0.18936605684169264, 0.910588734471407],
    CameraParallelScale=17.127280870003855,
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
    CameraPosition=[-0.24536403760173375, 0.415426694362479, 0.319815383718754],
    CameraFocalPoint=[50.40344403700881, -32.32066988036059, -26.922455777157392],
    CameraViewUp=[0.3673808013083842, -0.18936605684169264, 0.910588734471407],
    CameraParallelScale=17.127280870003855,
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