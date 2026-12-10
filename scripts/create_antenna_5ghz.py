# -*- coding: utf-8 -*-
"""
Automated Ansys HFSS script to generate a 5 GHz WiFi Microstrip Patch Antenna
with an inset feed on an FR-4 epoxy substrate.

Execution:
    In Ansys Electronics Desktop: Automation -> Run Script... (or Tools -> Run Script...)
"""

import ScriptEnv

ScriptEnv.Initialize("Ansoft.ElectronicsDesktop")
oDesktop.RestoreWindow()

# 1. Create Project and DrivenModal HFSS Design
oProject = oDesktop.NewProject()
oProject.InsertDesign("HFSS", "Anten_WiFi_5GHz", "DrivenModal", "")
oDesign = oProject.SetActiveDesign("Anten_WiFi_5GHz")
oEditor = oDesign.SetActiveEditor("3D Modeler")

# Set model units to millimeters
oEditor.SetModelUnits([
    "NAME:Units Parameter",
    "Units:=", "mm",
    "Rescale:=", False
])

# 2. Define parametric design variables (calculated for f0 = 5.0 GHz, FR4 er = 4.4, h = 1.6 mm)
variables = [
    ("Wg", "36mm"),      # Substrate / Ground plane width
    ("Lg", "36mm"),      # Substrate / Ground plane length
    ("h",  "1.6mm"),     # FR-4 substrate thickness
    ("Wp", "18.26mm"),   # Radiating patch width
    ("Lp", "13.76mm"),   # Radiating patch length
    ("Wf", "3.0mm"),     # 50-Ohm microstrip feedline width
    ("y0", "4.2mm"),     # Inset feed notch depth
    ("g",  "1.0mm")      # Inset feed gap width
]

new_props = ["NAME:NewProps"]
for name, val in variables:
    new_props.append([
        "NAME:" + name,
        "PropType:=", "VariableProp",
        "UserDef:=", True,
        "Value:=", val
    ])

oDesign.ChangeProperty([
    "NAME:AllTabs",
    [
        "NAME:LocalVariableTab",
        ["NAME:PropServers", "LocalVariables"],
        new_props
    ]
])

# 3.1. Create Dielectric Substrate (FR4_epoxy)
oEditor.CreateBox(
    [
        "NAME:BoxParameters",
        "XPosition:=", "-Wg/2",
        "YPosition:=", "-Lg/2",
        "ZPosition:=", "0mm",
        "XSize:=", "Wg",
        "YSize:=", "Lg",
        "ZSize:=", "h"
    ],
    [
        "NAME:Attributes",
        "Name:=", "Substrate",
        "Flags:=", "",
        "Color:=", "(0 128 0)",
        "Transparency:=", 0.4,
        "PartCoordinateSystem:=", "Global",
        "MaterialValue:=", "\"FR4_epoxy\"",
        "SolveInside:=", True
    ]
)

# 3.2. Create Bottom Ground Plane at z = 0
oEditor.CreateRectangle(
    [
        "NAME:RectangleParameters",
        "IsCovered:=", True,
        "XStart:=", "-Wg/2",
        "YStart:=", "-Lg/2",
        "ZStart:=", "0mm",
        "Width:=", "Wg",
        "Height:=", "Lg",
        "WhichAxis:=", "Z"
    ],
    [
        "NAME:Attributes",
        "Name:=", "Ground",
        "Flags:=", "",
        "Color:=", "(255 180 0)",
        "Transparency:=", 0,
        "PartCoordinateSystem:=", "Global",
        "MaterialValue:=", "\"vacuum\"",
        "SolveInside:=", True
    ]
)

# 3.3. Create Top Radiating Patch at z = h
oEditor.CreateRectangle(
    [
        "NAME:RectangleParameters",
        "IsCovered:=", True,
        "XStart:=", "-Wp/2",
        "YStart:=", "-Lp/2",
        "ZStart:=", "h",
        "Width:=", "Wp",
        "Height:=", "Lp",
        "WhichAxis:=", "Z"
    ],
    [
        "NAME:Attributes",
        "Name:=", "Patch",
        "Flags:=", "",
        "Color:=", "(255 180 0)",
        "Transparency:=", 0,
        "PartCoordinateSystem:=", "Global",
        "MaterialValue:=", "\"vacuum\"",
        "SolveInside:=", True
    ]
)

# Create Inset Feed Slot Cutout (width Wf + 2*g, depth y0 at bottom edge of Patch)
oEditor.CreateRectangle(
    [
        "NAME:RectangleParameters",
        "IsCovered:=", True,
        "XStart:=", "-(Wf/2 + g)",
        "YStart:=", "-Lp/2",
        "ZStart:=", "h",
        "Width:=", "Wf + 2*g",
        "Height:=", "y0",
        "WhichAxis:=", "Z"
    ],
    [
        "NAME:Attributes",
        "Name:=", "InsetCut",
        "Flags:=", "",
        "Color:=", "(200 0 0)",
        "Transparency:=", 0,
        "PartCoordinateSystem:=", "Global",
        "MaterialValue:=", "\"vacuum\"",
        "SolveInside:=", True
    ]
)

# Subtract InsetCut from Patch
oEditor.Subtract(
    [
        "NAME:Selections",
        "Blank Parts:=", "Patch",
        "Tool Parts:=", "InsetCut"
    ],
    [
        "NAME:SubtractParameters",
        "KeepOriginals:=", False
    ]
)

# Create 50-Ohm Microstrip Feedline extending from y = -Lg/2 into the inset notch
oEditor.CreateRectangle(
    [
        "NAME:RectangleParameters",
        "IsCovered:=", True,
        "XStart:=", "-Wf/2",
        "YStart:=", "-Lg/2",
        "ZStart:=", "h",
        "Width:=", "Wf",
        "Height:=", "(Lg - Lp)/2 + y0",
        "WhichAxis:=", "Z"
    ],
    [
        "NAME:Attributes",
        "Name:=", "Feedline",
        "Flags:=", "",
        "Color:=", "(255 180 0)",
        "Transparency:=", 0,
        "PartCoordinateSystem:=", "Global",
        "MaterialValue:=", "\"vacuum\"",
        "SolveInside:=", True
    ]
)

# Unite Patch and Feedline into a single continuous conductor
oEditor.Unite(
    [
        "NAME:Selections",
        "Selections:=", "Patch,Feedline"
    ],
    [
        "NAME:UniteParameters",
        "KeepOriginals:=", False
    ]
)

# 3.4. Assign Perfect E boundary condition to Ground and Patch
oBoundary = oDesign.GetModule("BoundarySetup")
oBoundary.AssignPerfectE([
    "NAME:PerfE_Metal",
    "Objects:=", ["Ground", "Patch"],
    "InfGroundPlane:=", False
])

# 4. Create vertical Port1 sheet at y = -Lg/2 and assign a 50-Ohm Lumped Port
oEditor.CreateRectangle(
    [
        "NAME:RectangleParameters",
        "IsCovered:=", True,
        "XStart:=", "-Wf/2",
        "YStart:=", "-Lg/2",
        "ZStart:=", "0mm",
        "Width:=", "h",
        "Height:=", "Wf",
        "WhichAxis:=", "Y"
    ],
    [
        "NAME:Attributes",
        "Name:=", "Port1",
        "Flags:=", "",
        "Color:=", "(255 0 0)",
        "Transparency:=", 0.2,
        "PartCoordinateSystem:=", "Global",
        "MaterialValue:=", "\"vacuum\"",
        "SolveInside:=", True
    ]
)

oBoundary.AssignLumpedPort([
    "NAME:1",
    "Objects:=", ["Port1"],
    "DoDeembed:=", False,
    "RenormalizeAllTerminals:=", True,
    [
        "NAME:Modes",
        [
            "NAME:Mode1",
            "ModeNum:=", 1,
            "UseIntLine:=", True,
            [
                "NAME:IntLine",
                "Start:=", ["0mm", "-Lg/2", "0mm"],
                "End:=", ["0mm", "-Lg/2", "h"]
            ],
            "AlignmentGroup:=", 0,
            "CharImp:=", "Zpi"
        ]
    ],
    "ShowReporterFilter:=", False,
    "ReporterFilter:=", [True],
    "Impedance:=", "50ohm"
])

# 5. Create Radiation AirBox with 20 mm padding (> lambda/4 at 5 GHz)
oEditor.CreateBox(
    [
        "NAME:BoxParameters",
        "XPosition:=", "-Wg/2 - 20mm",
        "YPosition:=", "-Lg/2 - 20mm",
        "ZPosition:=", "-20mm",
        "XSize:=", "Wg + 40mm",
        "YSize:=", "Lg + 40mm",
        "ZSize:=", "h + 40mm"
    ],
    [
        "NAME:Attributes",
        "Name:=", "AirBox",
        "Flags:=", "",
        "Color:=", "(128 200 255)",
        "Transparency:=", 0.9,
        "PartCoordinateSystem:=", "Global",
        "MaterialValue:=", "\"vacuum\"",
        "SolveInside:=", True
    ]
)

oBoundary.AssignRadiation([
    "NAME:Rad1",
    "Objects:=", ["AirBox"],
    "IsFssReference:=", False,
    "IsForPML:=", False
])

# Insert Far-Field Infinite Sphere setup for 3D radiation pattern and Gain evaluation
oRadField = oDesign.GetModule("RadField")
oRadField.InsertFarFieldSphereSetup([
    "NAME:Infinite Sphere1",
    "UseCustomRadiationSurface:=", False,
    "ThetaStart:=", "-180deg",
    "ThetaStop:=", "180deg",
    "ThetaStep:=", "5deg",
    "PhiStart:=", "0deg",
    "PhiStop:=", "360deg",
    "PhiStep:=", "5deg",
    "UseLocalCS:=", False
])

# 6. Configure Solution Setup (5 GHz) and Frequency Sweep (4 GHz to 6 GHz)
oAnalysis = oDesign.GetModule("AnalysisSetup")
oAnalysis.InsertSetup("HfssDriven", [
    "NAME:Setup1",
    "SolveType:=", "Single",
    "Frequency:=", "5GHz",
    "MaxDeltaS:=", 0.02,
    "UseMatrixConv:=", False,
    "MaximumPasses:=", 20,
    "MinimumPasses:=", 1,
    "MinimumConvergedPasses:=", 1,
    "PercentRefinement:=", 30,
    "IsEnabled:=", True
])

oAnalysis.InsertFrequencySweep("Setup1", [
    "NAME:Sweep",
    "IsEnabled:=", True,
    "RangeType:=", "LinearStep",
    "RangeStart:=", "4GHz",
    "RangeEnd:=", "6GHz",
    "RangeStep:=", "0.01GHz",
    "Type:=", "Interpolating",
    "SaveFields:=", False,
    "SaveRadFields:=", False,
    "InterpTolerance:=", 0.5,
    "InterpMaxSolns:=", 250,
    "InterpMinSolns:=", 0,
    "InterpMinSubranges:=", 1,
    "ExtrapToDC:=", False,
    "MinSolvedFreq:=", "0.01GHz",
    "InterpUseS:=", True,
    "InterpUsePortImped:=", False,
    "InterpUsePropConst:=", True,
    "UseDerivativeConvergence:=", False,
    "InterpDerivTolerance:=", 0.2,
    "UseFullBasis:=", True,
    "EnforcePassivity:=", True,
    "PassivityErrorTolerance:=", 0.0001
])

oEditor.FitAll()
