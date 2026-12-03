
# Single QUA script generated at 2026-11-10 14:12:36.970588
# QUA library version: 1.4.1


from qm import CompilerOptionArguments
from qm.qua import *

with program() as prog:
    r1 = declare_output_stream("client", stream_id='r1')
    r2 = declare_output_stream("client", stream_id='r2')
    r3 = declare_output_stream("client", stream_id='r3')
    v1 = declare(int, )
    v2 = declare(fixed, )
    v3 = declare(fixed, )
    v4 = declare(fixed, )
    v5 = declare(fixed, )
    set_dc_offset('Q1.z', 'single', 0.6911165056752695)
    set_dc_offset('Q2.z', 'single', -0.9624705029758112)
    set_dc_offset('Q3.z', 'single', 0.7307551594418056)
    set_dc_offset('Q4.z', 'single', 1.2200577412364806)
    set_dc_offset('Q5.z', 'single', 0.014928344058810572)
    set_dc_offset('Q6.z', 'single', 0.7480782566489713)
    wait(64, 'Q6.z')
    align('Q6.resonator', 'Q6.z', 'Q6.xy')
    align()
    with for_(v1,0,(v1<500),(v1+1)):
        save(v1, r1)
        wait(250000, 'Q6.xy', 'Q6.resonator')
        align('Q6.resonator', 'Q6.z', 'Q6.xy')
        align('Q6.resonator', 'Q6.z', 'Q6.xy')
        wait(4, 'Q6.resonator')
        measure('readout', 'Q6.resonator', dual_demod.full("iw1", "iw2", v4), dual_demod.full("iw3", "iw1", v5))
        save(v4, r2)
        save(v5, r3)
        wait(750, 'Q6.resonator')
        align('Q6.resonator', 'Q6.z', 'Q6.xy')
    with for_(v1,0,(v1<500),(v1+1)):
        save(v1, r1)
        wait(250000, 'Q6.xy', 'Q6.resonator')
        align('Q6.resonator', 'Q6.z', 'Q6.xy')
        play('x180', 'Q6.xy')
        align('Q6.resonator', 'Q6.z', 'Q6.xy')
        wait(4, 'Q6.resonator')
        measure('readout', 'Q6.resonator', dual_demod.full("iw1", "iw2", v4), dual_demod.full("iw3", "iw1", v5))
        save(v4, r2)
        save(v5, r3)
        wait(750, 'Q6.resonator')
        align('Q6.resonator', 'Q6.z', 'Q6.xy')
    with for_(v1,0,(v1<500),(v1+1)):
        save(v1, r1)
        wait(250000, 'Q6.xy', 'Q6.resonator')
        align('Q6.resonator', 'Q6.z', 'Q6.xy')
        update_frequency('Q6.xy', 91589403, 'Hz', False)
        play('x180', 'Q6.xy')
        update_frequency('Q6.xy', -158410596, 'Hz', False)
        play('EF_x180', 'Q6.xy', amplitude_scale=0.7)
        update_frequency('Q6.xy', 91589403, 'Hz', False)
        align('Q6.resonator', 'Q6.z', 'Q6.xy')
        align('Q6.resonator', 'Q6.z', 'Q6.xy')
        wait(4, 'Q6.resonator')
        measure('readout', 'Q6.resonator', dual_demod.full("iw1", "iw2", v4), dual_demod.full("iw3", "iw1", v5))
        save(v4, r2)
        save(v5, r3)
        wait(750, 'Q6.resonator')
        align('Q6.resonator', 'Q6.z', 'Q6.xy')
    with for_(v1,0,(v1<500),(v1+1)):
        save(v1, r1)
        wait(250000, 'Q6.xy', 'Q6.resonator')
        align('Q6.resonator', 'Q6.z', 'Q6.xy')
        update_frequency('Q6.xy', 91589403, 'Hz', False)
        play('x180', 'Q6.xy')
        update_frequency('Q6.xy', -158410596, 'Hz', False)
        play('EF_x180', 'Q6.xy', amplitude_scale=0.7)
        update_frequency('Q6.xy', 91589403, 'Hz', False)
        align('Q6.resonator', 'Q6.z', 'Q6.xy')
        play('x180', 'Q6.xy')
        align('Q6.resonator', 'Q6.z', 'Q6.xy')
        wait(4, 'Q6.resonator')
        measure('readout', 'Q6.resonator', dual_demod.full("iw1", "iw2", v4), dual_demod.full("iw3", "iw1", v5))
        save(v4, r2)
        save(v5, r3)
        wait(750, 'Q6.resonator')
        align('Q6.resonator', 'Q6.z', 'Q6.xy')
    with for_(v1,0,(v1<300),(v1+1)):
        save(v1, r1)
        wait(250000, 'Q6.xy', 'Q6.resonator')
        align('Q6.resonator', 'Q6.z', 'Q6.xy')
        update_frequency('Q6.xy', 91589403, 'Hz', False)
        play('x180', 'Q6.xy')
        update_frequency('Q6.xy', -158410596, 'Hz', False)
        play('EF_x180', 'Q6.xy', amplitude_scale=0.7)
        update_frequency('Q6.xy', 91589403, 'Hz', False)
        align('Q6.resonator', 'Q6.z', 'Q6.xy')
        align('Q6.resonator', 'Q6.z', 'Q6.xy')
        wait(7500, 'Q6.resonator')
        measure('readout', 'Q6.resonator', dual_demod.full("iw1", "iw2", v4), dual_demod.full("iw3", "iw1", v5))
        save(v4, r2)
        save(v5, r3)
        wait(750, 'Q6.resonator')
        align('Q6.resonator', 'Q6.z', 'Q6.xy')
    with for_(v1,0,(v1<300),(v1+1)):
        save(v1, r1)
        wait(250000, 'Q6.xy', 'Q6.resonator')
        align('Q6.resonator', 'Q6.z', 'Q6.xy')
        update_frequency('Q6.xy', 91589403, 'Hz', False)
        play('x180', 'Q6.xy')
        update_frequency('Q6.xy', -158410596, 'Hz', False)
        play('EF_x180', 'Q6.xy', amplitude_scale=0.7)
        update_frequency('Q6.xy', 91589403, 'Hz', False)
        align('Q6.resonator', 'Q6.z', 'Q6.xy')
        align('Q6.resonator', 'Q6.z', 'Q6.xy')
        wait(25000, 'Q6.resonator')
        measure('readout', 'Q6.resonator', dual_demod.full("iw1", "iw2", v4), dual_demod.full("iw3", "iw1", v5))
        save(v4, r2)
        save(v5, r3)
        wait(750, 'Q6.resonator')
        align('Q6.resonator', 'Q6.z', 'Q6.xy')
    with for_(v1,0,(v1<300),(v1+1)):
        save(v1, r1)
        wait(250000, 'Q6.xy', 'Q6.resonator')
        align('Q6.resonator', 'Q6.z', 'Q6.xy')
        update_frequency('Q6.xy', 91589403, 'Hz', False)
        play('x180', 'Q6.xy')
        update_frequency('Q6.xy', -158410596, 'Hz', False)
        play('EF_x180', 'Q6.xy', amplitude_scale=0.7)
        update_frequency('Q6.xy', 91589403, 'Hz', False)
        align('Q6.resonator', 'Q6.z', 'Q6.xy')
        align('Q6.resonator', 'Q6.z', 'Q6.xy')
        wait(50000, 'Q6.resonator')
        measure('readout', 'Q6.resonator', dual_demod.full("iw1", "iw2", v4), dual_demod.full("iw3", "iw1", v5))
        save(v4, r2)
        save(v5, r3)
        wait(750, 'Q6.resonator')
        align('Q6.resonator', 'Q6.z', 'Q6.xy')
    with for_(v1,0,(v1<500),(v1+1)):
        save(v1, r1)
        wait(250000, 'Q6.xy', 'Q6.resonator')
        align('Q6.resonator', 'Q6.z', 'Q6.xy')
        measure('readout_hi', 'Q6.resonator', dual_demod.full("iw1", "iw2", v2), dual_demod.full("iw3", "iw1", v3), amplitude_scale=1.511111111111111)
        align('Q6.resonator', 'Q6.z', 'Q6.xy')
        wait(750, 'Q6.resonator')
        measure('readout', 'Q6.resonator', dual_demod.full("iw1", "iw2", v4), dual_demod.full("iw3", "iw1", v5))
        save(v4, r2)
        save(v5, r3)
        wait(750, 'Q6.resonator')
        align('Q6.resonator', 'Q6.z', 'Q6.xy')
    with for_(v1,0,(v1<500),(v1+1)):
        save(v1, r1)
        wait(250000, 'Q6.xy', 'Q6.resonator')
        align('Q6.resonator', 'Q6.z', 'Q6.xy')
        measure('readout_hi', 'Q6.resonator', dual_demod.full("iw1", "iw2", v2), dual_demod.full("iw3", "iw1", v3), amplitude_scale=1.511111111111111)
        align('Q6.resonator', 'Q6.z', 'Q6.xy')
        wait(7500, 'Q6.resonator')
        measure('readout', 'Q6.resonator', dual_demod.full("iw1", "iw2", v4), dual_demod.full("iw3", "iw1", v5))
        save(v4, r2)
        save(v5, r3)
        wait(750, 'Q6.resonator')
        align('Q6.resonator', 'Q6.z', 'Q6.xy')
    with for_(v1,0,(v1<500),(v1+1)):
        save(v1, r1)
        wait(250000, 'Q6.xy', 'Q6.resonator')
        align('Q6.resonator', 'Q6.z', 'Q6.xy')
        measure('readout_hi', 'Q6.resonator', dual_demod.full("iw1", "iw2", v2), dual_demod.full("iw3", "iw1", v3), amplitude_scale=1.511111111111111)
        align('Q6.resonator', 'Q6.z', 'Q6.xy')
        wait(25000, 'Q6.resonator')
        measure('readout', 'Q6.resonator', dual_demod.full("iw1", "iw2", v4), dual_demod.full("iw3", "iw1", v5))
        save(v4, r2)
        save(v5, r3)
        wait(750, 'Q6.resonator')
        align('Q6.resonator', 'Q6.z', 'Q6.xy')
    with stream_processing():
        r1.save("n")
        r2.buffer(4400).save("I")
        r3.buffer(4400).save("Q")

config = {
    "controllers": {
        "con1": {
            "fems": {
                "5": {
                    "type": "LF",
                    "analog_outputs": {
                        "1": {
                            "delay": 0,
                            "shareable": False,
                            "sampling_rate": 1000000000,
                            "upsampling_mode": "pulse",
                            "output_mode": "amplified",
                            "offset": 0.0,
                        },
                        "2": {
                            "delay": 241,
                            "shareable": False,
                            "sampling_rate": 1000000000,
                            "upsampling_mode": "pulse",
                            "output_mode": "amplified",
                            "offset": 0.0,
                        },
                        "3": {
                            "delay": 240,
                            "shareable": False,
                            "sampling_rate": 1000000000,
                            "upsampling_mode": "pulse",
                            "output_mode": "amplified",
                            "offset": 0.0,
                        },
                        "4": {
                            "delay": 93,
                            "shareable": False,
                            "sampling_rate": 1000000000,
                            "upsampling_mode": "pulse",
                            "output_mode": "amplified",
                            "offset": 0.0,
                        },
                        "5": {
                            "delay": 240,
                            "shareable": False,
                            "sampling_rate": 1000000000,
                            "upsampling_mode": "pulse",
                            "output_mode": "amplified",
                            "offset": 0.0,
                        },
                        "6": {
                            "delay": 93,
                            "shareable": False,
                            "sampling_rate": 1000000000,
                            "upsampling_mode": "pulse",
                            "output_mode": "amplified",
                            "offset": 0.0,
                        },
                    },
                },
                "1": {
                    "type": "MW",
                    "analog_outputs": {
                        "1": {
                            "band": 2,
                            "delay": 0,
                            "shareable": False,
                            "sampling_rate": 1000000000,
                            "full_scale_power_dbm": 4,
                            "upconverter_frequency": 6150000000,
                        },
                        "2": {
                            "band": 2,
                            "delay": 0,
                            "shareable": False,
                            "sampling_rate": 1000000000,
                            "full_scale_power_dbm": 10,
                            "upconverter_frequency": 5200000000,
                        },
                        "3": {
                            "band": 2,
                            "delay": 0,
                            "shareable": False,
                            "sampling_rate": 1000000000,
                            "full_scale_power_dbm": 10,
                            "upconverter_frequency": 5200000000,
                        },
                        "4": {
                            "band": 2,
                            "delay": 0,
                            "shareable": False,
                            "sampling_rate": 1000000000,
                            "full_scale_power_dbm": 10,
                            "upconverter_frequency": 5200000000,
                        },
                        "5": {
                            "band": 2,
                            "delay": 0,
                            "shareable": False,
                            "sampling_rate": 1000000000,
                            "full_scale_power_dbm": 10,
                            "upconverter_frequency": 5200000000,
                        },
                        "6": {
                            "band": 2,
                            "delay": 0,
                            "shareable": False,
                            "sampling_rate": 1000000000,
                            "full_scale_power_dbm": 10,
                            "upconverter_frequency": 5200000000,
                        },
                        "7": {
                            "band": 2,
                            "delay": 0,
                            "shareable": False,
                            "sampling_rate": 1000000000,
                            "full_scale_power_dbm": 10,
                            "upconverter_frequency": 5000000000.0,
                        },
                    },
                    "analog_inputs": {
                        "1": {
                            "band": 2,
                            "downconverter_frequency": 6150000000,
                            "sampling_rate": 1000000000,
                            "shareable": False,
                        },
                    },
                },
            },
        },
    },
    "elements": {
        "Q1.xy": {
            "operations": {
                "x90": "Q1.xy.x90_DragCosine.pulse",
                "y90": "Q1.xy.y90_DragCosine.pulse",
                "-x90": "Q1.xy.-x90_DragCosine.pulse",
                "-y90": "Q1.xy.-y90_DragCosine.pulse",
                "x180": "Q1.xy.x180_DragCosine.pulse",
                "y180": "Q1.xy.y180_DragCosine.pulse",
                "EF_x180": "Q1.xy.EF_x180.pulse",
                "saturation": "Q1.xy.saturation.pulse",
                "x90_Square": "Q1.xy.x90_Square.pulse",
                "y90_Square": "Q1.xy.y90_Square.pulse",
                "-x90_Square": "Q1.xy.-x90_Square.pulse",
                "-y90_Square": "Q1.xy.-y90_Square.pulse",
                "x180_Square": "Q1.xy.x180_Square.pulse",
                "y180_Square": "Q1.xy.y180_Square.pulse",
                "x90_DragCosine": "Q1.xy.x90_DragCosine.pulse",
                "y90_DragCosine": "Q1.xy.y90_DragCosine.pulse",
                "-x90_DragCosine": "Q1.xy.-x90_DragCosine.pulse",
                "-y90_DragCosine": "Q1.xy.-y90_DragCosine.pulse",
                "x180_DragCosine": "Q1.xy.x180_DragCosine.pulse",
                "y180_DragCosine": "Q1.xy.y180_DragCosine.pulse",
            },
            "intermediate_frequency": 72141342.87402058,
            "core": "Q1",
            "MWInput": {
                "port": ('con1', 1, 2),
                "upconverter": 1,
            },
        },
        "Q1.resonator": {
            "operations": {
                "const": "Q1.resonator.const.pulse",
                "readout": "Q1.resonator.readout.pulse",
                "readout_GEF": "Q1.resonator.readout_GEF.pulse",
            },
            "intermediate_frequency": -233949527.0,
            "core": "Q1",
            "MWOutput": {
                "port": ('con1', 1, 1),
            },
            "smearing": 0,
            "time_of_flight": 416,
            "MWInput": {
                "port": ('con1', 1, 1),
                "upconverter": 1,
            },
        },
        "Q1.z": {
            "operations": {
                "const": "Q1.z.const.pulse",
            },
            "singleInput": {
                "port": ('con1', 5, 1),
            },
        },
        "Q2.xy": {
            "operations": {
                "x90": "Q2.xy.x90_DragCosine.pulse",
                "y90": "Q2.xy.y90_DragCosine.pulse",
                "-x90": "Q2.xy.-x90_DragCosine.pulse",
                "-y90": "Q2.xy.-y90_DragCosine.pulse",
                "x180": "Q2.xy.x180_DragCosine.pulse",
                "y180": "Q2.xy.y180_DragCosine.pulse",
                "EF_x180": "Q2.xy.EF_x180.pulse",
                "saturation": "Q2.xy.saturation.pulse",
                "x90_Square": "Q2.xy.x90_Square.pulse",
                "y90_Square": "Q2.xy.y90_Square.pulse",
                "-x90_Square": "Q2.xy.-x90_Square.pulse",
                "-y90_Square": "Q2.xy.-y90_Square.pulse",
                "x180_Square": "Q2.xy.x180_Square.pulse",
                "y180_Square": "Q2.xy.y180_Square.pulse",
                "x180_Gaussian": "Q2.xy.x180_Gaussian.pulse",
                "x90_DragCosine": "Q2.xy.x90_DragCosine.pulse",
                "y90_DragCosine": "Q2.xy.y90_DragCosine.pulse",
                "-x90_DragCosine": "Q2.xy.-x90_DragCosine.pulse",
                "-y90_DragCosine": "Q2.xy.-y90_DragCosine.pulse",
                "x180_DragCosine": "Q2.xy.x180_DragCosine.pulse",
                "y180_DragCosine": "Q2.xy.y180_DragCosine.pulse",
            },
            "intermediate_frequency": -94059214.70188046,
            "core": "Q2",
            "MWInput": {
                "port": ('con1', 1, 3),
                "upconverter": 1,
            },
        },
        "Q2.resonator": {
            "operations": {
                "const": "Q2.resonator.const.pulse",
                "readout": "Q2.resonator.readout.pulse",
                "readout_GEF": "Q2.resonator.readout_GEF.pulse",
            },
            "intermediate_frequency": -149570000.0,
            "core": "Q2",
            "MWOutput": {
                "port": ('con1', 1, 1),
            },
            "smearing": 0,
            "time_of_flight": 416,
            "MWInput": {
                "port": ('con1', 1, 1),
                "upconverter": 1,
            },
        },
        "Q2.z": {
            "operations": {
                "z0": "Q2.z.z0.pulse",
                "z90": "Q2.z.z90.pulse",
                "-z90": "Q2.z.-z90.pulse",
                "z180": "Q2.z.z180.pulse",
                "const": "Q2.z.const.pulse",
            },
            "singleInput": {
                "port": ('con1', 5, 2),
            },
        },
        "Q3.xy": {
            "operations": {
                "x90": "Q3.xy.x90_DragCosine.pulse",
                "y90": "Q3.xy.y90_DragCosine.pulse",
                "-x90": "Q3.xy.-x90_DragCosine.pulse",
                "-y90": "Q3.xy.-y90_DragCosine.pulse",
                "x180": "Q3.xy.x180_DragCosine.pulse",
                "y180": "Q3.xy.y180_DragCosine.pulse",
                "EF_x180": "Q3.xy.EF_x180.pulse",
                "saturation": "Q3.xy.saturation.pulse",
                "x90_Square": "Q3.xy.x90_Square.pulse",
                "y90_Square": "Q3.xy.y90_Square.pulse",
                "-x90_Square": "Q3.xy.-x90_Square.pulse",
                "-y90_Square": "Q3.xy.-y90_Square.pulse",
                "x180_Square": "Q3.xy.x180_Square.pulse",
                "y180_Square": "Q3.xy.y180_Square.pulse",
                "x180_Gaussian": "Q3.xy.x180_Gaussian.pulse",
                "x90_DragCosine": "Q3.xy.x90_DragCosine.pulse",
                "y90_DragCosine": "Q3.xy.y90_DragCosine.pulse",
                "-x90_DragCosine": "Q3.xy.-x90_DragCosine.pulse",
                "-y90_DragCosine": "Q3.xy.-y90_DragCosine.pulse",
                "x180_DragCosine": "Q3.xy.x180_DragCosine.pulse",
                "y180_DragCosine": "Q3.xy.y180_DragCosine.pulse",
            },
            "intermediate_frequency": -139037685.84837532,
            "core": "Q3",
            "MWInput": {
                "port": ('con1', 1, 4),
                "upconverter": 1,
            },
        },
        "Q3.resonator": {
            "operations": {
                "const": "Q3.resonator.const.pulse",
                "readout": "Q3.resonator.readout.pulse",
                "readout_GEF": "Q3.resonator.readout_GEF.pulse",
            },
            "intermediate_frequency": -63345000.0,
            "core": "Q3",
            "MWOutput": {
                "port": ('con1', 1, 1),
            },
            "smearing": 0,
            "time_of_flight": 416,
            "MWInput": {
                "port": ('con1', 1, 1),
                "upconverter": 1,
            },
        },
        "Q3.z": {
            "operations": {
                "z0": "Q3.z.z0.pulse",
                "z90": "Q3.z.z90.pulse",
                "-z90": "Q3.z.-z90.pulse",
                "z180": "Q3.z.z180.pulse",
                "const": "Q3.z.const.pulse",
            },
            "singleInput": {
                "port": ('con1', 5, 3),
            },
        },
        "Q4.xy": {
            "operations": {
                "x90": "Q4.xy.x90_DragCosine.pulse",
                "y90": "Q4.xy.y90_DragCosine.pulse",
                "-x90": "Q4.xy.-x90_DragCosine.pulse",
                "-y90": "Q4.xy.-y90_DragCosine.pulse",
                "x180": "Q4.xy.x180_DragCosine.pulse",
                "y180": "Q4.xy.y180_DragCosine.pulse",
                "EF_x180": "Q4.xy.EF_x180.pulse",
                "saturation": "Q4.xy.saturation.pulse",
                "x90_Square": "Q4.xy.x90_Square.pulse",
                "y90_Square": "Q4.xy.y90_Square.pulse",
                "-x90_Square": "Q4.xy.-x90_Square.pulse",
                "-y90_Square": "Q4.xy.-y90_Square.pulse",
                "x180_Square": "Q4.xy.x180_Square.pulse",
                "y180_Square": "Q4.xy.y180_Square.pulse",
                "x90_DragCosine": "Q4.xy.x90_DragCosine.pulse",
                "y90_DragCosine": "Q4.xy.y90_DragCosine.pulse",
                "-x90_DragCosine": "Q4.xy.-x90_DragCosine.pulse",
                "-y90_DragCosine": "Q4.xy.-y90_DragCosine.pulse",
                "x180_DragCosine": "Q4.xy.x180_DragCosine.pulse",
                "y180_DragCosine": "Q4.xy.y180_DragCosine.pulse",
            },
            "intermediate_frequency": -153716645.12288475,
            "core": "Q4",
            "MWInput": {
                "port": ('con1', 1, 5),
                "upconverter": 1,
            },
        },
        "Q4.resonator": {
            "operations": {
                "const": "Q4.resonator.const.pulse",
                "readout": "Q4.resonator.readout.pulse",
                "readout_GEF": "Q4.resonator.readout_GEF.pulse",
            },
            "intermediate_frequency": 56795000.0,
            "core": "Q4",
            "MWOutput": {
                "port": ('con1', 1, 1),
            },
            "smearing": 0,
            "time_of_flight": 416,
            "MWInput": {
                "port": ('con1', 1, 1),
                "upconverter": 1,
            },
        },
        "Q4.z": {
            "operations": {
                "z0": "Q4.z.z0.pulse",
                "z90": "Q4.z.z90.pulse",
                "-z90": "Q4.z.-z90.pulse",
                "z180": "Q4.z.z180.pulse",
                "const": "Q4.z.const.pulse",
            },
            "singleInput": {
                "port": ('con1', 5, 4),
            },
        },
        "Q5.xy": {
            "operations": {
                "x90": "Q5.xy.x90_DragCosine.pulse",
                "y90": "Q5.xy.y90_DragCosine.pulse",
                "-x90": "Q5.xy.-x90_DragCosine.pulse",
                "-y90": "Q5.xy.-y90_DragCosine.pulse",
                "x180": "Q5.xy.x180_DragCosine.pulse",
                "y180": "Q5.xy.y180_DragCosine.pulse",
                "saturation": "Q5.xy.saturation.pulse",
                "x90_Square": "Q5.xy.x90_Square.pulse",
                "y90_Square": "Q5.xy.y90_Square.pulse",
                "-x90_Square": "Q5.xy.-x90_Square.pulse",
                "-y90_Square": "Q5.xy.-y90_Square.pulse",
                "x180_Square": "Q5.xy.x180_Square.pulse",
                "y180_Square": "Q5.xy.y180_Square.pulse",
                "x90_DragCosine": "Q5.xy.x90_DragCosine.pulse",
                "y90_DragCosine": "Q5.xy.y90_DragCosine.pulse",
                "-x90_DragCosine": "Q5.xy.-x90_DragCosine.pulse",
                "-y90_DragCosine": "Q5.xy.-y90_DragCosine.pulse",
                "x180_DragCosine": "Q5.xy.x180_DragCosine.pulse",
                "y180_DragCosine": "Q5.xy.y180_DragCosine.pulse",
            },
            "intermediate_frequency": -103477591.97253895,
            "core": "Q5",
            "MWInput": {
                "port": ('con1', 1, 6),
                "upconverter": 1,
            },
        },
        "Q5.resonator": {
            "operations": {
                "const": "Q5.resonator.const.pulse",
                "readout": "Q5.resonator.readout.pulse",
            },
            "intermediate_frequency": 152515000.0,
            "core": "Q5",
            "MWOutput": {
                "port": ('con1', 1, 1),
            },
            "smearing": 0,
            "time_of_flight": 416,
            "MWInput": {
                "port": ('con1', 1, 1),
                "upconverter": 1,
            },
        },
        "Q5.z": {
            "operations": {
                "z0": "Q5.z.z0.pulse",
                "z90": "Q5.z.z90.pulse",
                "-z90": "Q5.z.-z90.pulse",
                "z180": "Q5.z.z180.pulse",
                "const": "Q5.z.const.pulse",
            },
            "singleInput": {
                "port": ('con1', 5, 5),
            },
        },
        "Q6.xy": {
            "operations": {
                "x90": "Q6.xy.x90_DragCosine.pulse",
                "y90": "Q6.xy.y90_DragCosine.pulse",
                "-x90": "Q6.xy.-x90_DragCosine.pulse",
                "-y90": "Q6.xy.-y90_DragCosine.pulse",
                "x180": "Q6.xy.x180_DragCosine.pulse",
                "y180": "Q6.xy.y180_DragCosine.pulse",
                "saturation": "Q6.xy.saturation.pulse",
                "x90_Square": "Q6.xy.x90_Square.pulse",
                "y90_Square": "Q6.xy.y90_Square.pulse",
                "-x90_Square": "Q6.xy.-x90_Square.pulse",
                "-y90_Square": "Q6.xy.-y90_Square.pulse",
                "x180_Square": "Q6.xy.x180_Square.pulse",
                "y180_Square": "Q6.xy.y180_Square.pulse",
                "x90_DragCosine": "Q6.xy.x90_DragCosine.pulse",
                "y90_DragCosine": "Q6.xy.y90_DragCosine.pulse",
                "-x90_DragCosine": "Q6.xy.-x90_DragCosine.pulse",
                "-y90_DragCosine": "Q6.xy.-y90_DragCosine.pulse",
                "x180_DragCosine": "Q6.xy.x180_DragCosine.pulse",
                "y180_DragCosine": "Q6.xy.y180_DragCosine.pulse",
                "ef_probe": "Q6.xy.ef_probe.pulse",
                "EF_x180": "Q6.xy.EF_x180.pulse",
            },
            "intermediate_frequency": 91589403.3947649,
            "core": "Q6",
            "MWInput": {
                "port": ('con1', 1, 7),
                "upconverter": 1,
            },
        },
        "Q6.resonator": {
            "operations": {
                "const": "Q6.resonator.const.pulse",
                "readout": "Q6.resonator.readout.pulse",
                "readout_hi": "Q6.resonator.readout_hi.pulse",
            },
            "intermediate_frequency": 253095000.0,
            "core": "Q6",
            "MWOutput": {
                "port": ('con1', 1, 1),
            },
            "smearing": 0,
            "time_of_flight": 416,
            "MWInput": {
                "port": ('con1', 1, 1),
                "upconverter": 1,
            },
        },
        "Q6.z": {
            "operations": {
                "z0": "Q6.z.z0.pulse",
                "z90": "Q6.z.z90.pulse",
                "-z90": "Q6.z.-z90.pulse",
                "z180": "Q6.z.z180.pulse",
                "const": "Q6.z.const.pulse",
            },
            "singleInput": {
                "port": ('con1', 5, 6),
            },
        },
    },
    "pulses": {
        "const_pulse": {
            "operation": "control",
            "length": 1000,
            "waveforms": {
                "I": "const_wf",
                "Q": "zero_wf",
            },
        },
        "Q1.xy.EF_x180.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "I": "Q1.xy.EF_x180.wf.I",
                "Q": "Q1.xy.EF_x180.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q1.xy.saturation.pulse": {
            "operation": "control",
            "length": 20000,
            "waveforms": {
                "I": "Q1.xy.saturation.wf.I",
                "Q": "Q1.xy.saturation.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q1.xy.x90_Square.pulse": {
            "operation": "control",
            "length": 40,
            "waveforms": {
                "I": "Q1.xy.x90_Square.wf.I",
                "Q": "Q1.xy.x90_Square.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q1.xy.y90_Square.pulse": {
            "operation": "control",
            "length": 40,
            "waveforms": {
                "I": "Q1.xy.y90_Square.wf.I",
                "Q": "Q1.xy.y90_Square.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q1.xy.-x90_Square.pulse": {
            "operation": "control",
            "length": 40,
            "waveforms": {
                "I": "Q1.xy.-x90_Square.wf.I",
                "Q": "Q1.xy.-x90_Square.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q1.xy.-y90_Square.pulse": {
            "operation": "control",
            "length": 40,
            "waveforms": {
                "I": "Q1.xy.-y90_Square.wf.I",
                "Q": "Q1.xy.-y90_Square.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q1.xy.x180_Square.pulse": {
            "operation": "control",
            "length": 40,
            "waveforms": {
                "I": "Q1.xy.x180_Square.wf.I",
                "Q": "Q1.xy.x180_Square.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q1.xy.y180_Square.pulse": {
            "operation": "control",
            "length": 40,
            "waveforms": {
                "I": "Q1.xy.y180_Square.wf.I",
                "Q": "Q1.xy.y180_Square.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q1.xy.x90_DragCosine.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "I": "Q1.xy.x90_DragCosine.wf.I",
                "Q": "Q1.xy.x90_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q1.xy.y90_DragCosine.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "I": "Q1.xy.y90_DragCosine.wf.I",
                "Q": "Q1.xy.y90_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q1.xy.-x90_DragCosine.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "I": "Q1.xy.-x90_DragCosine.wf.I",
                "Q": "Q1.xy.-x90_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q1.xy.-y90_DragCosine.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "I": "Q1.xy.-y90_DragCosine.wf.I",
                "Q": "Q1.xy.-y90_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q1.xy.x180_DragCosine.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "I": "Q1.xy.x180_DragCosine.wf.I",
                "Q": "Q1.xy.x180_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q1.xy.y180_DragCosine.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "I": "Q1.xy.y180_DragCosine.wf.I",
                "Q": "Q1.xy.y180_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q1.resonator.const.pulse": {
            "operation": "control",
            "length": 100,
            "waveforms": {
                "I": "Q1.resonator.const.wf.I",
                "Q": "Q1.resonator.const.wf.Q",
            },
        },
        "Q1.resonator.readout.pulse": {
            "operation": "measurement",
            "length": 1500,
            "waveforms": {
                "I": "Q1.resonator.readout.wf.I",
                "Q": "Q1.resonator.readout.wf.Q",
            },
            "digital_marker": "ON",
            "integration_weights": {
                "iw1": "Q1.resonator.readout.iw1",
                "iw2": "Q1.resonator.readout.iw2",
                "iw3": "Q1.resonator.readout.iw3",
            },
        },
        "Q1.resonator.readout_GEF.pulse": {
            "operation": "measurement",
            "length": 3000,
            "waveforms": {
                "I": "Q1.resonator.readout_GEF.wf.I",
                "Q": "Q1.resonator.readout_GEF.wf.Q",
            },
            "digital_marker": "ON",
            "integration_weights": {
                "iw1": "Q1.resonator.readout_GEF.iw1",
                "iw2": "Q1.resonator.readout_GEF.iw2",
                "iw3": "Q1.resonator.readout_GEF.iw3",
            },
        },
        "Q1.z.const.pulse": {
            "operation": "control",
            "length": 100,
            "waveforms": {
                "single": "Q1.z.const.wf",
            },
        },
        "Q2.xy.EF_x180.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "I": "Q2.xy.EF_x180.wf.I",
                "Q": "Q2.xy.EF_x180.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q2.xy.saturation.pulse": {
            "operation": "control",
            "length": 20000,
            "waveforms": {
                "I": "Q2.xy.saturation.wf.I",
                "Q": "Q2.xy.saturation.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q2.xy.x90_Square.pulse": {
            "operation": "control",
            "length": 40,
            "waveforms": {
                "I": "Q2.xy.x90_Square.wf.I",
                "Q": "Q2.xy.x90_Square.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q2.xy.y90_Square.pulse": {
            "operation": "control",
            "length": 40,
            "waveforms": {
                "I": "Q2.xy.y90_Square.wf.I",
                "Q": "Q2.xy.y90_Square.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q2.xy.-x90_Square.pulse": {
            "operation": "control",
            "length": 40,
            "waveforms": {
                "I": "Q2.xy.-x90_Square.wf.I",
                "Q": "Q2.xy.-x90_Square.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q2.xy.-y90_Square.pulse": {
            "operation": "control",
            "length": 40,
            "waveforms": {
                "I": "Q2.xy.-y90_Square.wf.I",
                "Q": "Q2.xy.-y90_Square.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q2.xy.x180_Square.pulse": {
            "operation": "control",
            "length": 40,
            "waveforms": {
                "I": "Q2.xy.x180_Square.wf.I",
                "Q": "Q2.xy.x180_Square.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q2.xy.y180_Square.pulse": {
            "operation": "control",
            "length": 40,
            "waveforms": {
                "I": "Q2.xy.y180_Square.wf.I",
                "Q": "Q2.xy.y180_Square.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q2.xy.x180_Gaussian.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "I": "Q2.xy.x180_Gaussian.wf.I",
                "Q": "Q2.xy.x180_Gaussian.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q2.xy.x90_DragCosine.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "I": "Q2.xy.x90_DragCosine.wf.I",
                "Q": "Q2.xy.x90_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q2.xy.y90_DragCosine.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "I": "Q2.xy.y90_DragCosine.wf.I",
                "Q": "Q2.xy.y90_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q2.xy.-x90_DragCosine.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "I": "Q2.xy.-x90_DragCosine.wf.I",
                "Q": "Q2.xy.-x90_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q2.xy.-y90_DragCosine.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "I": "Q2.xy.-y90_DragCosine.wf.I",
                "Q": "Q2.xy.-y90_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q2.xy.x180_DragCosine.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "I": "Q2.xy.x180_DragCosine.wf.I",
                "Q": "Q2.xy.x180_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q2.xy.y180_DragCosine.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "I": "Q2.xy.y180_DragCosine.wf.I",
                "Q": "Q2.xy.y180_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q2.resonator.const.pulse": {
            "operation": "control",
            "length": 100,
            "waveforms": {
                "I": "Q2.resonator.const.wf.I",
                "Q": "Q2.resonator.const.wf.Q",
            },
        },
        "Q2.resonator.readout.pulse": {
            "operation": "measurement",
            "length": 2000,
            "waveforms": {
                "I": "Q2.resonator.readout.wf.I",
                "Q": "Q2.resonator.readout.wf.Q",
            },
            "digital_marker": "ON",
            "integration_weights": {
                "iw1": "Q2.resonator.readout.iw1",
                "iw2": "Q2.resonator.readout.iw2",
                "iw3": "Q2.resonator.readout.iw3",
            },
        },
        "Q2.resonator.readout_GEF.pulse": {
            "operation": "measurement",
            "length": 2000,
            "waveforms": {
                "I": "Q2.resonator.readout_GEF.wf.I",
                "Q": "Q2.resonator.readout_GEF.wf.Q",
            },
            "digital_marker": "ON",
            "integration_weights": {
                "iw1": "Q2.resonator.readout_GEF.iw1",
                "iw2": "Q2.resonator.readout_GEF.iw2",
                "iw3": "Q2.resonator.readout_GEF.iw3",
            },
        },
        "Q2.z.z0.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "single": "Q2.z.z0.wf",
            },
        },
        "Q2.z.z90.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "single": "Q2.z.z90.wf",
            },
        },
        "Q2.z.-z90.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "single": "Q2.z.-z90.wf",
            },
        },
        "Q2.z.z180.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "single": "Q2.z.z180.wf",
            },
        },
        "Q2.z.const.pulse": {
            "operation": "control",
            "length": 100,
            "waveforms": {
                "single": "Q2.z.const.wf",
            },
        },
        "Q3.xy.EF_x180.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "I": "Q3.xy.EF_x180.wf.I",
                "Q": "Q3.xy.EF_x180.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q3.xy.saturation.pulse": {
            "operation": "control",
            "length": 20000,
            "waveforms": {
                "I": "Q3.xy.saturation.wf.I",
                "Q": "Q3.xy.saturation.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q3.xy.x90_Square.pulse": {
            "operation": "control",
            "length": 40,
            "waveforms": {
                "I": "Q3.xy.x90_Square.wf.I",
                "Q": "Q3.xy.x90_Square.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q3.xy.y90_Square.pulse": {
            "operation": "control",
            "length": 40,
            "waveforms": {
                "I": "Q3.xy.y90_Square.wf.I",
                "Q": "Q3.xy.y90_Square.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q3.xy.-x90_Square.pulse": {
            "operation": "control",
            "length": 40,
            "waveforms": {
                "I": "Q3.xy.-x90_Square.wf.I",
                "Q": "Q3.xy.-x90_Square.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q3.xy.-y90_Square.pulse": {
            "operation": "control",
            "length": 40,
            "waveforms": {
                "I": "Q3.xy.-y90_Square.wf.I",
                "Q": "Q3.xy.-y90_Square.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q3.xy.x180_Square.pulse": {
            "operation": "control",
            "length": 40,
            "waveforms": {
                "I": "Q3.xy.x180_Square.wf.I",
                "Q": "Q3.xy.x180_Square.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q3.xy.y180_Square.pulse": {
            "operation": "control",
            "length": 40,
            "waveforms": {
                "I": "Q3.xy.y180_Square.wf.I",
                "Q": "Q3.xy.y180_Square.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q3.xy.x180_Gaussian.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "I": "Q3.xy.x180_Gaussian.wf.I",
                "Q": "Q3.xy.x180_Gaussian.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q3.xy.x90_DragCosine.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "I": "Q3.xy.x90_DragCosine.wf.I",
                "Q": "Q3.xy.x90_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q3.xy.y90_DragCosine.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "I": "Q3.xy.y90_DragCosine.wf.I",
                "Q": "Q3.xy.y90_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q3.xy.-x90_DragCosine.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "I": "Q3.xy.-x90_DragCosine.wf.I",
                "Q": "Q3.xy.-x90_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q3.xy.-y90_DragCosine.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "I": "Q3.xy.-y90_DragCosine.wf.I",
                "Q": "Q3.xy.-y90_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q3.xy.x180_DragCosine.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "I": "Q3.xy.x180_DragCosine.wf.I",
                "Q": "Q3.xy.x180_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q3.xy.y180_DragCosine.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "I": "Q3.xy.y180_DragCosine.wf.I",
                "Q": "Q3.xy.y180_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q3.resonator.const.pulse": {
            "operation": "control",
            "length": 100,
            "waveforms": {
                "I": "Q3.resonator.const.wf.I",
                "Q": "Q3.resonator.const.wf.Q",
            },
        },
        "Q3.resonator.readout.pulse": {
            "operation": "measurement",
            "length": 1700,
            "waveforms": {
                "I": "Q3.resonator.readout.wf.I",
                "Q": "Q3.resonator.readout.wf.Q",
            },
            "digital_marker": "ON",
            "integration_weights": {
                "iw1": "Q3.resonator.readout.iw1",
                "iw2": "Q3.resonator.readout.iw2",
                "iw3": "Q3.resonator.readout.iw3",
            },
        },
        "Q3.resonator.readout_GEF.pulse": {
            "operation": "measurement",
            "length": 3000,
            "waveforms": {
                "I": "Q3.resonator.readout_GEF.wf.I",
                "Q": "Q3.resonator.readout_GEF.wf.Q",
            },
            "digital_marker": "ON",
            "integration_weights": {
                "iw1": "Q3.resonator.readout_GEF.iw1",
                "iw2": "Q3.resonator.readout_GEF.iw2",
                "iw3": "Q3.resonator.readout_GEF.iw3",
            },
        },
        "Q3.z.z0.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "single": "Q3.z.z0.wf",
            },
        },
        "Q3.z.z90.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "single": "Q3.z.z90.wf",
            },
        },
        "Q3.z.-z90.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "single": "Q3.z.-z90.wf",
            },
        },
        "Q3.z.z180.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "single": "Q3.z.z180.wf",
            },
        },
        "Q3.z.const.pulse": {
            "operation": "control",
            "length": 100,
            "waveforms": {
                "single": "Q3.z.const.wf",
            },
        },
        "Q4.xy.EF_x180.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "I": "Q4.xy.EF_x180.wf.I",
                "Q": "Q4.xy.EF_x180.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q4.xy.saturation.pulse": {
            "operation": "control",
            "length": 20000,
            "waveforms": {
                "I": "Q4.xy.saturation.wf.I",
                "Q": "Q4.xy.saturation.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q4.xy.x90_Square.pulse": {
            "operation": "control",
            "length": 40,
            "waveforms": {
                "I": "Q4.xy.x90_Square.wf.I",
                "Q": "Q4.xy.x90_Square.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q4.xy.y90_Square.pulse": {
            "operation": "control",
            "length": 40,
            "waveforms": {
                "I": "Q4.xy.y90_Square.wf.I",
                "Q": "Q4.xy.y90_Square.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q4.xy.-x90_Square.pulse": {
            "operation": "control",
            "length": 40,
            "waveforms": {
                "I": "Q4.xy.-x90_Square.wf.I",
                "Q": "Q4.xy.-x90_Square.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q4.xy.-y90_Square.pulse": {
            "operation": "control",
            "length": 40,
            "waveforms": {
                "I": "Q4.xy.-y90_Square.wf.I",
                "Q": "Q4.xy.-y90_Square.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q4.xy.x180_Square.pulse": {
            "operation": "control",
            "length": 40,
            "waveforms": {
                "I": "Q4.xy.x180_Square.wf.I",
                "Q": "Q4.xy.x180_Square.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q4.xy.y180_Square.pulse": {
            "operation": "control",
            "length": 40,
            "waveforms": {
                "I": "Q4.xy.y180_Square.wf.I",
                "Q": "Q4.xy.y180_Square.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q4.xy.x90_DragCosine.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "I": "Q4.xy.x90_DragCosine.wf.I",
                "Q": "Q4.xy.x90_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q4.xy.y90_DragCosine.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "I": "Q4.xy.y90_DragCosine.wf.I",
                "Q": "Q4.xy.y90_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q4.xy.-x90_DragCosine.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "I": "Q4.xy.-x90_DragCosine.wf.I",
                "Q": "Q4.xy.-x90_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q4.xy.-y90_DragCosine.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "I": "Q4.xy.-y90_DragCosine.wf.I",
                "Q": "Q4.xy.-y90_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q4.xy.x180_DragCosine.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "I": "Q4.xy.x180_DragCosine.wf.I",
                "Q": "Q4.xy.x180_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q4.xy.y180_DragCosine.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "I": "Q4.xy.y180_DragCosine.wf.I",
                "Q": "Q4.xy.y180_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q4.resonator.const.pulse": {
            "operation": "control",
            "length": 100,
            "waveforms": {
                "I": "Q4.resonator.const.wf.I",
                "Q": "Q4.resonator.const.wf.Q",
            },
        },
        "Q4.resonator.readout.pulse": {
            "operation": "measurement",
            "length": 2000,
            "waveforms": {
                "I": "Q4.resonator.readout.wf.I",
                "Q": "Q4.resonator.readout.wf.Q",
            },
            "digital_marker": "ON",
            "integration_weights": {
                "iw1": "Q4.resonator.readout.iw1",
                "iw2": "Q4.resonator.readout.iw2",
                "iw3": "Q4.resonator.readout.iw3",
            },
        },
        "Q4.resonator.readout_GEF.pulse": {
            "operation": "measurement",
            "length": 3000,
            "waveforms": {
                "I": "Q4.resonator.readout_GEF.wf.I",
                "Q": "Q4.resonator.readout_GEF.wf.Q",
            },
            "digital_marker": "ON",
            "integration_weights": {
                "iw1": "Q4.resonator.readout_GEF.iw1",
                "iw2": "Q4.resonator.readout_GEF.iw2",
                "iw3": "Q4.resonator.readout_GEF.iw3",
            },
        },
        "Q4.z.z0.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "single": "Q4.z.z0.wf",
            },
        },
        "Q4.z.z90.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "single": "Q4.z.z90.wf",
            },
        },
        "Q4.z.-z90.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "single": "Q4.z.-z90.wf",
            },
        },
        "Q4.z.z180.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "single": "Q4.z.z180.wf",
            },
        },
        "Q4.z.const.pulse": {
            "operation": "control",
            "length": 100,
            "waveforms": {
                "single": "Q4.z.const.wf",
            },
        },
        "Q5.xy.saturation.pulse": {
            "operation": "control",
            "length": 20000,
            "waveforms": {
                "I": "Q5.xy.saturation.wf.I",
                "Q": "Q5.xy.saturation.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q5.xy.x90_Square.pulse": {
            "operation": "control",
            "length": 40,
            "waveforms": {
                "I": "Q5.xy.x90_Square.wf.I",
                "Q": "Q5.xy.x90_Square.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q5.xy.y90_Square.pulse": {
            "operation": "control",
            "length": 40,
            "waveforms": {
                "I": "Q5.xy.y90_Square.wf.I",
                "Q": "Q5.xy.y90_Square.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q5.xy.-x90_Square.pulse": {
            "operation": "control",
            "length": 40,
            "waveforms": {
                "I": "Q5.xy.-x90_Square.wf.I",
                "Q": "Q5.xy.-x90_Square.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q5.xy.-y90_Square.pulse": {
            "operation": "control",
            "length": 40,
            "waveforms": {
                "I": "Q5.xy.-y90_Square.wf.I",
                "Q": "Q5.xy.-y90_Square.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q5.xy.x180_Square.pulse": {
            "operation": "control",
            "length": 40,
            "waveforms": {
                "I": "Q5.xy.x180_Square.wf.I",
                "Q": "Q5.xy.x180_Square.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q5.xy.y180_Square.pulse": {
            "operation": "control",
            "length": 40,
            "waveforms": {
                "I": "Q5.xy.y180_Square.wf.I",
                "Q": "Q5.xy.y180_Square.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q5.xy.x90_DragCosine.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "I": "Q5.xy.x90_DragCosine.wf.I",
                "Q": "Q5.xy.x90_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q5.xy.y90_DragCosine.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "I": "Q5.xy.y90_DragCosine.wf.I",
                "Q": "Q5.xy.y90_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q5.xy.-x90_DragCosine.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "I": "Q5.xy.-x90_DragCosine.wf.I",
                "Q": "Q5.xy.-x90_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q5.xy.-y90_DragCosine.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "I": "Q5.xy.-y90_DragCosine.wf.I",
                "Q": "Q5.xy.-y90_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q5.xy.x180_DragCosine.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "I": "Q5.xy.x180_DragCosine.wf.I",
                "Q": "Q5.xy.x180_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q5.xy.y180_DragCosine.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "I": "Q5.xy.y180_DragCosine.wf.I",
                "Q": "Q5.xy.y180_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q5.resonator.const.pulse": {
            "operation": "control",
            "length": 100,
            "waveforms": {
                "I": "Q5.resonator.const.wf.I",
                "Q": "Q5.resonator.const.wf.Q",
            },
        },
        "Q5.resonator.readout.pulse": {
            "operation": "measurement",
            "length": 2000,
            "waveforms": {
                "I": "Q5.resonator.readout.wf.I",
                "Q": "Q5.resonator.readout.wf.Q",
            },
            "digital_marker": "ON",
            "integration_weights": {
                "iw1": "Q5.resonator.readout.iw1",
                "iw2": "Q5.resonator.readout.iw2",
                "iw3": "Q5.resonator.readout.iw3",
            },
        },
        "Q5.z.z0.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "single": "Q5.z.z0.wf",
            },
        },
        "Q5.z.z90.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "single": "Q5.z.z90.wf",
            },
        },
        "Q5.z.-z90.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "single": "Q5.z.-z90.wf",
            },
        },
        "Q5.z.z180.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "single": "Q5.z.z180.wf",
            },
        },
        "Q5.z.const.pulse": {
            "operation": "control",
            "length": 100,
            "waveforms": {
                "single": "Q5.z.const.wf",
            },
        },
        "Q6.xy.saturation.pulse": {
            "operation": "control",
            "length": 20000,
            "waveforms": {
                "I": "Q6.xy.saturation.wf.I",
                "Q": "Q6.xy.saturation.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q6.xy.x90_Square.pulse": {
            "operation": "control",
            "length": 20,
            "waveforms": {
                "I": "Q6.xy.x90_Square.wf.I",
                "Q": "Q6.xy.x90_Square.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q6.xy.y90_Square.pulse": {
            "operation": "control",
            "length": 20,
            "waveforms": {
                "I": "Q6.xy.y90_Square.wf.I",
                "Q": "Q6.xy.y90_Square.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q6.xy.-x90_Square.pulse": {
            "operation": "control",
            "length": 20,
            "waveforms": {
                "I": "Q6.xy.-x90_Square.wf.I",
                "Q": "Q6.xy.-x90_Square.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q6.xy.-y90_Square.pulse": {
            "operation": "control",
            "length": 20,
            "waveforms": {
                "I": "Q6.xy.-y90_Square.wf.I",
                "Q": "Q6.xy.-y90_Square.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q6.xy.x180_Square.pulse": {
            "operation": "control",
            "length": 20,
            "waveforms": {
                "I": "Q6.xy.x180_Square.wf.I",
                "Q": "Q6.xy.x180_Square.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q6.xy.y180_Square.pulse": {
            "operation": "control",
            "length": 20,
            "waveforms": {
                "I": "Q6.xy.y180_Square.wf.I",
                "Q": "Q6.xy.y180_Square.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q6.xy.x90_DragCosine.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "I": "Q6.xy.x90_DragCosine.wf.I",
                "Q": "Q6.xy.x90_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q6.xy.y90_DragCosine.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "I": "Q6.xy.y90_DragCosine.wf.I",
                "Q": "Q6.xy.y90_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q6.xy.-x90_DragCosine.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "I": "Q6.xy.-x90_DragCosine.wf.I",
                "Q": "Q6.xy.-x90_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q6.xy.-y90_DragCosine.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "I": "Q6.xy.-y90_DragCosine.wf.I",
                "Q": "Q6.xy.-y90_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q6.xy.x180_DragCosine.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "I": "Q6.xy.x180_DragCosine.wf.I",
                "Q": "Q6.xy.x180_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q6.xy.y180_DragCosine.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "I": "Q6.xy.y180_DragCosine.wf.I",
                "Q": "Q6.xy.y180_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q6.xy.ef_probe.pulse": {
            "operation": "control",
            "length": 100,
            "waveforms": {
                "I": "Q6.xy.ef_probe.wf.I",
                "Q": "Q6.xy.ef_probe.wf.Q",
            },
        },
        "Q6.xy.EF_x180.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "I": "Q6.xy.EF_x180.wf.I",
                "Q": "Q6.xy.EF_x180.wf.Q",
            },
            "digital_marker": "ON",
        },
        "Q6.resonator.const.pulse": {
            "operation": "control",
            "length": 100,
            "waveforms": {
                "I": "Q6.resonator.const.wf.I",
                "Q": "Q6.resonator.const.wf.Q",
            },
        },
        "Q6.resonator.readout.pulse": {
            "operation": "measurement",
            "length": 2000,
            "waveforms": {
                "I": "Q6.resonator.readout.wf.I",
                "Q": "Q6.resonator.readout.wf.Q",
            },
            "digital_marker": "ON",
            "integration_weights": {
                "iw1": "Q6.resonator.readout.iw1",
                "iw2": "Q6.resonator.readout.iw2",
                "iw3": "Q6.resonator.readout.iw3",
            },
        },
        "Q6.resonator.readout_hi.pulse": {
            "operation": "measurement",
            "length": 2000,
            "waveforms": {
                "I": "Q6.resonator.readout_hi.wf.I",
                "Q": "Q6.resonator.readout_hi.wf.Q",
            },
            "digital_marker": "ON",
            "integration_weights": {
                "iw1": "Q6.resonator.readout_hi.iw1",
                "iw2": "Q6.resonator.readout_hi.iw2",
                "iw3": "Q6.resonator.readout_hi.iw3",
            },
        },
        "Q6.z.z0.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "single": "Q6.z.z0.wf",
            },
        },
        "Q6.z.z90.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "single": "Q6.z.z90.wf",
            },
        },
        "Q6.z.-z90.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "single": "Q6.z.-z90.wf",
            },
        },
        "Q6.z.z180.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "single": "Q6.z.z180.wf",
            },
        },
        "Q6.z.const.pulse": {
            "operation": "control",
            "length": 100,
            "waveforms": {
                "single": "Q6.z.const.wf",
            },
        },
    },
    "waveforms": {
        "zero_wf": {
            "type": "constant",
            "sample": 0.0,
        },
        "const_wf": {
            "type": "constant",
            "sample": 0.1,
        },
        "Q1.xy.EF_x180.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0003474574735158862), np.float64(0.0013836295072172397), np.float64(0.0030900255866152834), np.float64(0.005436195033247888), np.float64(0.008380270397758108), np.float64(0.01186971458551982), np.float64(0.015842258382335942), np.float64(0.020227011650040996), np.float64(0.024945728362696037), np.float64(0.029914202908775257), np.float64(0.03504377274229855), np.float64(0.04024290056806491), np.float64(0.04541880782685391), np.float64(0.050479130331012936), np.float64(0.05533356650557402), np.float64(0.05989548882199839), np.float64(0.0640834896684755), np.float64(0.0678228340706844), np.float64(0.0710467933391809), np.float64(0.07369783584444176), np.float64(0.07572865367015616), np.float64(0.07710300682411331)] + [0.07779636994172177] * 2 + [np.float64(0.07710300682411331), np.float64(0.07572865367015616), np.float64(0.07369783584444176), np.float64(0.07104679333918093), np.float64(0.06782283407068439), np.float64(0.0640834896684755), np.float64(0.059895488821998404), np.float64(0.055333566505574035), np.float64(0.05047913033101295), np.float64(0.04541880782685391), np.float64(0.04024290056806491), np.float64(0.03504377274229855), np.float64(0.029914202908775264), np.float64(0.02494572836269606), np.float64(0.020227011650041017), np.float64(0.015842258382335966), np.float64(0.011869714585519837), np.float64(0.0083802703977581), np.float64(0.005436195033247897), np.float64(0.0030900255866152877), np.float64(0.001383629507217244), np.float64(0.00034745747351589047), np.float64(0.0)],
        },
        "Q1.xy.EF_x180.wf.Q": {
            "type": "arbitrary",
            "samples": [0.0] * 48,
        },
        "Q1.xy.saturation.wf.I": {
            "type": "constant",
            "sample": 0.021577948205837635,
        },
        "Q1.xy.saturation.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "Q1.xy.x90_Square.wf.I": {
            "type": "constant",
            "sample": 0.05,
        },
        "Q1.xy.x90_Square.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "Q1.xy.y90_Square.wf.I": {
            "type": "constant",
            "sample": -0.05600920201614627,
        },
        "Q1.xy.y90_Square.wf.Q": {
            "type": "constant",
            "sample": 0.11174958295006973,
        },
        "Q1.xy.-x90_Square.wf.I": {
            "type": "constant",
            "sample": -0.125,
        },
        "Q1.xy.-x90_Square.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "Q1.xy.-y90_Square.wf.I": {
            "type": "constant",
            "sample": 0.05600920201614627,
        },
        "Q1.xy.-y90_Square.wf.Q": {
            "type": "constant",
            "sample": -0.11174958295006973,
        },
        "Q1.xy.x180_Square.wf.I": {
            "type": "constant",
            "sample": 0.1,
        },
        "Q1.xy.x180_Square.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "Q1.xy.y180_Square.wf.I": {
            "type": "constant",
            "sample": -0.11201840403229255,
        },
        "Q1.xy.y180_Square.wf.Q": {
            "type": "constant",
            "sample": 0.22349916590013946,
        },
        "Q1.xy.x90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00020906226063925333), np.float64(0.0008325183215631329), np.float64(0.0018592425945945005), np.float64(0.003270913160757563), np.float64(0.005042338725356044), np.float64(0.0071419081572238335), np.float64(0.009532154590109525), np.float64(0.01217042401979229), np.float64(0.015009636465797671), np.float64(0.017999126114764508), np.float64(0.02108554545308467), np.float64(0.024213817254547205), np.float64(0.02732811743474487), np.float64(0.030372871233182892), np.float64(0.03329374494619661), np.float64(0.03603861551318049), np.float64(0.03855850065383952), np.float64(0.04080843295814146), np.float64(0.042748262330814135), np.float64(0.04434337247074682), np.float64(0.04556529859970354), np.float64(0.04639223541696509)] + [0.046809426215436954] * 2 + [np.float64(0.04639223541696509), np.float64(0.04556529859970354), np.float64(0.04434337247074682), np.float64(0.04274826233081415), np.float64(0.040808432958141454), np.float64(0.03855850065383953), np.float64(0.036038615513180494), np.float64(0.03329374494619661), np.float64(0.0303728712331829), np.float64(0.02732811743474487), np.float64(0.024213817254547205), np.float64(0.02108554545308467), np.float64(0.017999126114764508), np.float64(0.015009636465797685), np.float64(0.012170424019792302), np.float64(0.009532154590109539), np.float64(0.007141908157223844), np.float64(0.005042338725356039), np.float64(0.003270913160757568), np.float64(0.001859242594594503), np.float64(0.0008325183215631355), np.float64(0.00020906226063925593), np.float64(0.0)],
        },
        "Q1.xy.x90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.0003823709852189055), np.float64(-0.0007579185511480429), np.float64(-0.0011199410425765197), np.float64(-0.0014619781595683226), np.float64(-0.0017779262416677231), np.float64(-0.002062147187864709), np.float64(-0.002309569068641074), np.float64(-0.0025157766346728338), np.float64(-0.002677090107059001), np.float64(-0.002790630843063258), np.float64(-0.00285437270556178), np.float64(-0.002867178219508207), np.float64(-0.002828818870202797), np.float64(-0.0027399791811426547), np.float64(-0.00260224449868371), np.float64(-0.0024180727014974377), np.float64(-0.0021907503396677384), np.float64(-0.0019243339861268287), np.float64(-0.0016235778470151683), np.float64(-0.001293848922760248), np.float64(-0.00094103123382682), np.float64(-0.0005714208202323109), np.float64(-0.00019161338856354452), np.float64(0.0001916133885635438), np.float64(0.0005714208202323102), np.float64(0.0009410312338268205), np.float64(0.0012938489227602465), np.float64(0.0016235778470151665), np.float64(0.0019243339861268291), np.float64(0.0021907503396677375), np.float64(0.0024180727014974377), np.float64(0.00260224449868371), np.float64(0.0027399791811426547), np.float64(0.002828818870202797), np.float64(0.002867178219508207), np.float64(0.00285437270556178), np.float64(0.002790630843063258), np.float64(0.002677090107059002), np.float64(0.0025157766346728346), np.float64(0.0023095690686410755), np.float64(0.0020621471878647098), np.float64(0.0017779262416677225), np.float64(0.001461978159568324), np.float64(0.0011199410425765206), np.float64(0.000757918551148044), np.float64(0.0003823709852189064), np.float64(-1.8453401990774556e-18)],
        },
        "Q1.xy.y90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0003823709852189055), np.float64(0.0007579185511480429), np.float64(0.00111994104257652), np.float64(0.0014619781595683228), np.float64(0.0017779262416677234), np.float64(0.0020621471878647093), np.float64(0.0023095690686410746), np.float64(0.0025157766346728346), np.float64(0.002677090107059002), np.float64(0.0027906308430632595), np.float64(0.0028543727055617813), np.float64(0.0028671782195082082), np.float64(0.0028288188702027986), np.float64(0.0027399791811426565), np.float64(0.002602244498683712), np.float64(0.00241807270149744), np.float64(0.0021907503396677405), np.float64(0.0019243339861268313), np.float64(0.0016235778470151709), np.float64(0.0012938489227602508), np.float64(0.0009410312338268229), np.float64(0.0005714208202323137), np.float64(0.0001916133885635474), np.float64(-0.00019161338856354092), np.float64(-0.0005714208202323074), np.float64(-0.0009410312338268177), np.float64(-0.0012938489227602437), np.float64(-0.001623577847015164), np.float64(-0.0019243339861268265), np.float64(-0.0021907503396677353), np.float64(-0.0024180727014974355), np.float64(-0.0026022444986837077), np.float64(-0.002739979181142653), np.float64(-0.002828818870202795), np.float64(-0.0028671782195082056), np.float64(-0.0028543727055617787), np.float64(-0.002790630843063257), np.float64(-0.002677090107059001), np.float64(-0.0025157766346728338), np.float64(-0.002309569068641075), np.float64(-0.0020621471878647093), np.float64(-0.0017779262416677223), np.float64(-0.0014619781595683237), np.float64(-0.0011199410425765204), np.float64(-0.000757918551148044), np.float64(-0.0003823709852189064), np.float64(1.8453401990774556e-18)],
        },
        "Q1.xy.y90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0002090622606392533), np.float64(0.0008325183215631329), np.float64(0.0018592425945945005), np.float64(0.003270913160757563), np.float64(0.005042338725356044), np.float64(0.0071419081572238335), np.float64(0.009532154590109525), np.float64(0.01217042401979229), np.float64(0.015009636465797671), np.float64(0.017999126114764508), np.float64(0.02108554545308467), np.float64(0.024213817254547205), np.float64(0.02732811743474487), np.float64(0.030372871233182892), np.float64(0.03329374494619661), np.float64(0.03603861551318049), np.float64(0.03855850065383952), np.float64(0.04080843295814146), np.float64(0.042748262330814135), np.float64(0.04434337247074682), np.float64(0.04556529859970354), np.float64(0.04639223541696509)] + [0.046809426215436954] * 2 + [np.float64(0.04639223541696509), np.float64(0.04556529859970354), np.float64(0.04434337247074682), np.float64(0.04274826233081415), np.float64(0.040808432958141454), np.float64(0.03855850065383953), np.float64(0.036038615513180494), np.float64(0.03329374494619661), np.float64(0.0303728712331829), np.float64(0.02732811743474487), np.float64(0.024213817254547205), np.float64(0.02108554545308467), np.float64(0.017999126114764508), np.float64(0.015009636465797685), np.float64(0.012170424019792302), np.float64(0.009532154590109539), np.float64(0.007141908157223844), np.float64(0.005042338725356039), np.float64(0.003270913160757568), np.float64(0.001859242594594503), np.float64(0.0008325183215631355), np.float64(0.00020906226063925596), np.float64(-1.1299449840690728e-34)],
        },
        "Q1.xy.-x90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.00020906226063925327), np.float64(-0.0008325183215631328), np.float64(-0.0018592425945945003), np.float64(-0.003270913160757563), np.float64(-0.005042338725356044), np.float64(-0.0071419081572238335), np.float64(-0.009532154590109525), np.float64(-0.01217042401979229), np.float64(-0.015009636465797671), np.float64(-0.017999126114764508), np.float64(-0.02108554545308467), np.float64(-0.024213817254547205), np.float64(-0.02732811743474487), np.float64(-0.030372871233182892), np.float64(-0.03329374494619661), np.float64(-0.03603861551318049), np.float64(-0.03855850065383952), np.float64(-0.04080843295814146), np.float64(-0.042748262330814135), np.float64(-0.04434337247074682), np.float64(-0.04556529859970354), np.float64(-0.04639223541696509)] + [-0.046809426215436954] * 2 + [np.float64(-0.04639223541696509), np.float64(-0.04556529859970354), np.float64(-0.04434337247074682), np.float64(-0.04274826233081415), np.float64(-0.040808432958141454), np.float64(-0.03855850065383953), np.float64(-0.036038615513180494), np.float64(-0.03329374494619661), np.float64(-0.0303728712331829), np.float64(-0.02732811743474487), np.float64(-0.024213817254547205), np.float64(-0.02108554545308467), np.float64(-0.017999126114764508), np.float64(-0.015009636465797685), np.float64(-0.012170424019792302), np.float64(-0.009532154590109539), np.float64(-0.007141908157223844), np.float64(-0.005042338725356039), np.float64(-0.003270913160757568), np.float64(-0.0018592425945945033), np.float64(-0.0008325183215631356), np.float64(-0.00020906226063925599), np.float64(2.2598899681381456e-34)],
        },
        "Q1.xy.-x90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0003823709852189055), np.float64(0.000757918551148043), np.float64(0.00111994104257652), np.float64(0.001461978159568323), np.float64(0.0017779262416677238), np.float64(0.0020621471878647098), np.float64(0.0023095690686410755), np.float64(0.002515776634672835), np.float64(0.0026770901070590027), np.float64(0.0027906308430632604), np.float64(0.0028543727055617826), np.float64(0.00286717821950821), np.float64(0.0028288188702028003), np.float64(0.0027399791811426586), np.float64(0.0026022444986837138), np.float64(0.002418072701497442), np.float64(0.002190750339667743), np.float64(0.0019243339861268337), np.float64(0.0016235778470151735), np.float64(0.0012938489227602534), np.float64(0.0009410312338268256), np.float64(0.0005714208202323165), np.float64(0.00019161338856355024), np.float64(-0.00019161338856353807), np.float64(-0.0005714208202323046), np.float64(-0.000941031233826815), np.float64(-0.001293848922760241), np.float64(-0.0016235778470151613), np.float64(-0.0019243339861268242), np.float64(-0.0021907503396677327), np.float64(-0.0024180727014974333), np.float64(-0.002602244498683706), np.float64(-0.002739979181142651), np.float64(-0.0028288188702027934), np.float64(-0.002867178219508204), np.float64(-0.0028543727055617774), np.float64(-0.002790630843063256), np.float64(-0.002677090107059), np.float64(-0.0025157766346728333), np.float64(-0.002309569068641074), np.float64(-0.002062147187864709), np.float64(-0.0017779262416677218), np.float64(-0.0014619781595683235), np.float64(-0.0011199410425765204), np.float64(-0.0007579185511480439), np.float64(-0.0003823709852189064), np.float64(1.8453401990774556e-18)],
        },
        "Q1.xy.-y90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.0003823709852189055), np.float64(-0.0007579185511480429), np.float64(-0.0011199410425765195), np.float64(-0.0014619781595683224), np.float64(-0.001777926241667723), np.float64(-0.0020621471878647085), np.float64(-0.0023095690686410738), np.float64(-0.002515776634672833), np.float64(-0.002677090107059), np.float64(-0.002790630843063257), np.float64(-0.0028543727055617787), np.float64(-0.0028671782195082056), np.float64(-0.002828818870202795), np.float64(-0.002739979181142653), np.float64(-0.0026022444986837077), np.float64(-0.0024180727014974355), np.float64(-0.002190750339667736), np.float64(-0.001924333986126826), np.float64(-0.0016235778470151657), np.float64(-0.0012938489227602452), np.float64(-0.0009410312338268172), np.float64(-0.0005714208202323081), np.float64(-0.00019161338856354165), np.float64(0.00019161338856354666), np.float64(0.0005714208202323131), np.float64(0.0009410312338268233), np.float64(0.0012938489227602493), np.float64(0.0016235778470151691), np.float64(0.0019243339861268317), np.float64(0.0021907503396677397), np.float64(0.00241807270149744), np.float64(0.002602244498683712), np.float64(0.0027399791811426565), np.float64(0.0028288188702027986), np.float64(0.0028671782195082082), np.float64(0.0028543727055617813), np.float64(0.0027906308430632595), np.float64(0.0026770901070590027), np.float64(0.0025157766346728355), np.float64(0.002309569068641076), np.float64(0.00206214718786471), np.float64(0.0017779262416677227), np.float64(0.0014619781595683241), np.float64(0.0011199410425765208), np.float64(0.000757918551148044), np.float64(0.0003823709852189064), np.float64(-1.8453401990774556e-18)],
        },
        "Q1.xy.-y90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.00020906226063925336), np.float64(-0.0008325183215631329), np.float64(-0.0018592425945945005), np.float64(-0.003270913160757563), np.float64(-0.005042338725356044), np.float64(-0.0071419081572238335), np.float64(-0.009532154590109525), np.float64(-0.01217042401979229), np.float64(-0.015009636465797671), np.float64(-0.017999126114764508), np.float64(-0.02108554545308467), np.float64(-0.024213817254547205), np.float64(-0.02732811743474487), np.float64(-0.030372871233182892), np.float64(-0.03329374494619661), np.float64(-0.03603861551318049), np.float64(-0.03855850065383952), np.float64(-0.04080843295814146), np.float64(-0.042748262330814135), np.float64(-0.04434337247074682), np.float64(-0.04556529859970354), np.float64(-0.04639223541696509)] + [-0.046809426215436954] * 2 + [np.float64(-0.04639223541696509), np.float64(-0.04556529859970354), np.float64(-0.04434337247074682), np.float64(-0.04274826233081415), np.float64(-0.040808432958141454), np.float64(-0.03855850065383953), np.float64(-0.036038615513180494), np.float64(-0.03329374494619661), np.float64(-0.0303728712331829), np.float64(-0.02732811743474487), np.float64(-0.024213817254547205), np.float64(-0.02108554545308467), np.float64(-0.017999126114764508), np.float64(-0.015009636465797685), np.float64(-0.012170424019792302), np.float64(-0.009532154590109539), np.float64(-0.007141908157223844), np.float64(-0.005042338725356039), np.float64(-0.003270913160757568), np.float64(-0.001859242594594503), np.float64(-0.0008325183215631355), np.float64(-0.0002090622606392559), np.float64(-1.1299449840690728e-34)],
        },
        "Q1.xy.x180_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00041812452127850666), np.float64(0.0016650366431262657), np.float64(0.003718485189189001), np.float64(0.006541826321515126), np.float64(0.010084677450712088), np.float64(0.014283816314447667), np.float64(0.01906430918021905), np.float64(0.02434084803958458), np.float64(0.030019272931595342), np.float64(0.035998252229529015), np.float64(0.04217109090616934), np.float64(0.04842763450909441), np.float64(0.05465623486948974), np.float64(0.060745742466365785), np.float64(0.06658748989239321), np.float64(0.07207723102636097), np.float64(0.07711700130767904), np.float64(0.08161686591628292), np.float64(0.08549652466162827), np.float64(0.08868674494149364), np.float64(0.09113059719940708), np.float64(0.09278447083393018)] + [0.09361885243087391] * 2 + [np.float64(0.09278447083393018), np.float64(0.09113059719940708), np.float64(0.08868674494149364), np.float64(0.0854965246616283), np.float64(0.08161686591628291), np.float64(0.07711700130767905), np.float64(0.07207723102636099), np.float64(0.06658748989239321), np.float64(0.0607457424663658), np.float64(0.05465623486948974), np.float64(0.04842763450909441), np.float64(0.04217109090616934), np.float64(0.035998252229529015), np.float64(0.03001927293159537), np.float64(0.024340848039584605), np.float64(0.019064309180219077), np.float64(0.014283816314447688), np.float64(0.010084677450712077), np.float64(0.006541826321515136), np.float64(0.003718485189189006), np.float64(0.001665036643126271), np.float64(0.00041812452127851186), np.float64(0.0)],
        },
        "Q1.xy.x180_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.000764741970437811), np.float64(-0.0015158371022960858), np.float64(-0.0022398820851530395), np.float64(-0.002923956319136645), np.float64(-0.0035558524833354463), np.float64(-0.004124294375729418), np.float64(-0.004619138137282148), np.float64(-0.0050315532693456675), np.float64(-0.005354180214118002), np.float64(-0.005581261686126516), np.float64(-0.00570874541112356), np.float64(-0.005734356439016414), np.float64(-0.005657637740405594), np.float64(-0.0054799583622853094), np.float64(-0.00520448899736742), np.float64(-0.004836145402994875), np.float64(-0.004381500679335477), np.float64(-0.0038486679722536574), np.float64(-0.0032471556940303365), np.float64(-0.002587697845520496), np.float64(-0.00188206246765364), np.float64(-0.0011428416404646218), np.float64(-0.00038322677712708905), np.float64(0.0003832267771270876), np.float64(0.0011428416404646205), np.float64(0.001882062467653641), np.float64(0.002587697845520493), np.float64(0.003247155694030333), np.float64(0.0038486679722536583), np.float64(0.004381500679335475), np.float64(0.004836145402994875), np.float64(0.00520448899736742), np.float64(0.0054799583622853094), np.float64(0.005657637740405594), np.float64(0.005734356439016414), np.float64(0.00570874541112356), np.float64(0.005581261686126516), np.float64(0.005354180214118004), np.float64(0.005031553269345669), np.float64(0.004619138137282151), np.float64(0.0041242943757294195), np.float64(0.003555852483335445), np.float64(0.002923956319136648), np.float64(0.002239882085153041), np.float64(0.001515837102296088), np.float64(0.0007647419704378128), np.float64(-3.690680398154911e-18)],
        },
        "Q1.xy.y180_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.000764741970437811), np.float64(0.0015158371022960858), np.float64(0.00223988208515304), np.float64(0.0029239563191366456), np.float64(0.0035558524833354467), np.float64(0.004124294375729419), np.float64(0.004619138137282149), np.float64(0.005031553269345669), np.float64(0.005354180214118004), np.float64(0.005581261686126519), np.float64(0.005708745411123563), np.float64(0.0057343564390164165), np.float64(0.005657637740405597), np.float64(0.005479958362285313), np.float64(0.005204488997367424), np.float64(0.00483614540299488), np.float64(0.004381500679335481), np.float64(0.0038486679722536626), np.float64(0.0032471556940303417), np.float64(0.0025876978455205016), np.float64(0.0018820624676536457), np.float64(0.0011428416404646274), np.float64(0.0003832267771270948), np.float64(-0.00038322677712708184), np.float64(-0.0011428416404646148), np.float64(-0.0018820624676536353), np.float64(-0.0025876978455204873), np.float64(-0.003247155694030328), np.float64(-0.003848667972253653), np.float64(-0.004381500679335471), np.float64(-0.004836145402994871), np.float64(-0.005204488997367415), np.float64(-0.005479958362285306), np.float64(-0.00565763774040559), np.float64(-0.005734356439016411), np.float64(-0.005708745411123557), np.float64(-0.005581261686126514), np.float64(-0.005354180214118002), np.float64(-0.0050315532693456675), np.float64(-0.00461913813728215), np.float64(-0.004124294375729419), np.float64(-0.0035558524833354446), np.float64(-0.0029239563191366474), np.float64(-0.0022398820851530408), np.float64(-0.001515837102296088), np.float64(-0.0007647419704378128), np.float64(3.690680398154911e-18)],
        },
        "Q1.xy.y180_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0004181245212785066), np.float64(0.0016650366431262657), np.float64(0.003718485189189001), np.float64(0.006541826321515126), np.float64(0.010084677450712088), np.float64(0.014283816314447667), np.float64(0.01906430918021905), np.float64(0.02434084803958458), np.float64(0.030019272931595342), np.float64(0.035998252229529015), np.float64(0.04217109090616934), np.float64(0.04842763450909441), np.float64(0.05465623486948974), np.float64(0.060745742466365785), np.float64(0.06658748989239321), np.float64(0.07207723102636097), np.float64(0.07711700130767904), np.float64(0.08161686591628292), np.float64(0.08549652466162827), np.float64(0.08868674494149364), np.float64(0.09113059719940708), np.float64(0.09278447083393018)] + [0.09361885243087391] * 2 + [np.float64(0.09278447083393018), np.float64(0.09113059719940708), np.float64(0.08868674494149364), np.float64(0.0854965246616283), np.float64(0.08161686591628291), np.float64(0.07711700130767905), np.float64(0.07207723102636099), np.float64(0.06658748989239321), np.float64(0.0607457424663658), np.float64(0.05465623486948974), np.float64(0.04842763450909441), np.float64(0.04217109090616934), np.float64(0.035998252229529015), np.float64(0.03001927293159537), np.float64(0.024340848039584605), np.float64(0.019064309180219077), np.float64(0.014283816314447688), np.float64(0.010084677450712077), np.float64(0.006541826321515136), np.float64(0.003718485189189006), np.float64(0.001665036643126271), np.float64(0.0004181245212785119), np.float64(-2.2598899681381456e-34)],
        },
        "Q1.resonator.const.wf.I": {
            "type": "constant",
            "sample": 0.125,
        },
        "Q1.resonator.const.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "Q1.resonator.readout.wf.I": {
            "type": "constant",
            "sample": 0.006980364142531257,
        },
        "Q1.resonator.readout.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "Q1.resonator.readout_GEF.wf.I": {
            "type": "constant",
            "sample": 0.004188218485518754,
        },
        "Q1.resonator.readout_GEF.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "Q1.z.const.wf": {
            "type": "constant",
            "sample": 0.1,
        },
        "Q2.xy.EF_x180.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0002001686384654054), np.float64(0.0007971025397661271), np.float64(0.001780149404291824), np.float64(0.0031317667374562235), np.float64(0.004827834895928598), np.float64(0.006838087503240408), np.float64(0.009126651553990403), np.float64(0.011652687568475867), np.float64(0.014371118374175396), np.float64(0.01723343350896046), np.float64(0.02018855489144132), np.float64(0.023183748310539484), np.float64(0.026165564468733686), np.float64(0.02908079278604041), np.float64(0.03187741094407429), np.float64(0.03450551322555209), np.float64(0.03691820108299995), np.float64(0.03907242004444407), np.float64(0.040929728021483064), np.float64(0.04245698130926627), np.float64(0.04362692603669186), np.float64(0.04441868451238243)] + [0.044818127787582186] * 2 + [np.float64(0.04441868451238243), np.float64(0.04362692603669186), np.float64(0.04245698130926627), np.float64(0.04092972802148308), np.float64(0.03907242004444406), np.float64(0.03691820108299996), np.float64(0.034505513225552106), np.float64(0.0318774109440743), np.float64(0.029080792786040418), np.float64(0.026165564468733686), np.float64(0.023183748310539484), np.float64(0.02018855489144132), np.float64(0.01723343350896046), np.float64(0.014371118374175408), np.float64(0.01165268756847588), np.float64(0.009126651553990416), np.float64(0.006838087503240418), np.float64(0.004827834895928593), np.float64(0.0031317667374562287), np.float64(0.0017801494042918265), np.float64(0.0007971025397661296), np.float64(0.0002001686384654079), np.float64(0.0)],
        },
        "Q2.xy.EF_x180.wf.Q": {
            "type": "arbitrary",
            "samples": [0.0] * 48,
        },
        "Q2.xy.saturation.wf.I": {
            "type": "constant",
            "sample": 0.018157794820583762,
        },
        "Q2.xy.saturation.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "Q2.xy.x90_Square.wf.I": {
            "type": "constant",
            "sample": 0.05,
        },
        "Q2.xy.x90_Square.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "Q2.xy.y90_Square.wf.I": {
            "type": "constant",
            "sample": -0.05600920201614627,
        },
        "Q2.xy.y90_Square.wf.Q": {
            "type": "constant",
            "sample": 0.11174958295006973,
        },
        "Q2.xy.-x90_Square.wf.I": {
            "type": "constant",
            "sample": -0.125,
        },
        "Q2.xy.-x90_Square.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "Q2.xy.-y90_Square.wf.I": {
            "type": "constant",
            "sample": 0.05600920201614627,
        },
        "Q2.xy.-y90_Square.wf.Q": {
            "type": "constant",
            "sample": -0.11174958295006973,
        },
        "Q2.xy.x180_Square.wf.I": {
            "type": "constant",
            "sample": 0.1,
        },
        "Q2.xy.x180_Square.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "Q2.xy.y180_Square.wf.I": {
            "type": "constant",
            "sample": -0.11201840403229255,
        },
        "Q2.xy.y180_Square.wf.Q": {
            "type": "constant",
            "sample": 0.22349916590013946,
        },
        "Q2.xy.x180_Gaussian.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0015118219027009314), np.float64(0.0033224546659150495), np.float64(0.005464963152984123), np.float64(0.007969281185284664), np.float64(0.010860160634296364), np.float64(0.01415494085026286), np.float64(0.017861245358291172), np.float64(0.02197474117764612), np.float64(0.026477118698595432), np.float64(0.03133446340935281), np.float64(0.03649619186199104), np.float64(0.04189471081323892), np.float64(0.047445929342590974), np.float64(0.05305070928496921), np.float64(0.0585972815353759), np.float64(0.06396458837978214), np.float64(0.0690264401419044), np.float64(0.07365630432974546), np.float64(0.07773248380580604), np.float64(0.08114339373381359), np.float64(0.08379262062496753), np.float64(0.08560344449228606)] + [0.0865225284864287] * 2 + [np.float64(0.08560344449228606), np.float64(0.08379262062496753), np.float64(0.08114339373381359), np.float64(0.07773248380580604), np.float64(0.07365630432974546), np.float64(0.0690264401419044), np.float64(0.06396458837978214), np.float64(0.0585972815353759), np.float64(0.05305070928496921), np.float64(0.047445929342590974), np.float64(0.04189471081323892), np.float64(0.03649619186199104), np.float64(0.03133446340935281), np.float64(0.026477118698595432), np.float64(0.02197474117764612), np.float64(0.017861245358291172), np.float64(0.01415494085026286), np.float64(0.010860160634296364), np.float64(0.007969281185284664), np.float64(0.005464963152984123), np.float64(0.0033224546659150495), np.float64(0.0015118219027009314), np.float64(0.0)],
        },
        "Q2.xy.x180_Gaussian.wf.Q": {
            "type": "arbitrary",
            "samples": [0.0] * 48,
        },
        "Q2.xy.x90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00020350073609201266), np.float64(0.0008103714689114706), np.float64(0.0018097825758541727), np.float64(0.003183899542040239), np.float64(0.004908201217654644), np.float64(0.006951917398446584), np.float64(0.00927857792075329), np.float64(0.011846663472434592), np.float64(0.014610346505981657), np.float64(0.017520309032187965), np.float64(0.020524622700835087), np.float64(0.0235696754633325), np.float64(0.026601128280994788), np.float64(0.02956488480647432), np.float64(0.03240805673436122), np.float64(0.03507990759424636), np.float64(0.03753275814423776), np.float64(0.03972283720816173), np.float64(0.04161106277323857), np.float64(0.043163739409526634), np.float64(0.04435315956566775), np.float64(0.0451580980107977)] + [0.045564190599293786] * 2 + [np.float64(0.0451580980107977), np.float64(0.04435315956566775), np.float64(0.043163739409526634), np.float64(0.04161106277323858), np.float64(0.03972283720816172), np.float64(0.03753275814423777), np.float64(0.03507990759424637), np.float64(0.03240805673436123), np.float64(0.029564884806474324), np.float64(0.026601128280994788), np.float64(0.0235696754633325), np.float64(0.020524622700835087), np.float64(0.01752030903218797), np.float64(0.01461034650598167), np.float64(0.011846663472434606), np.float64(0.009278577920753303), np.float64(0.0069519173984465945), np.float64(0.004908201217654639), np.float64(0.0031838995420402443), np.float64(0.0018097825758541751), np.float64(0.0008103714689114731), np.float64(0.0002035007360920152), np.float64(0.0)],
        },
        "Q2.xy.x90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-9.004147925101167e-05), np.float64(-0.0001784761661716668), np.float64(-0.00026372594167880966), np.float64(-0.00034426952150891057), np.float64(-0.00041866960357178867), np.float64(-0.00048559851664046116), np.float64(-0.0005438619126756421), np.float64(-0.0005924200799947984), np.float64(-0.0006304064969517553), np.float64(-0.0006571432950360008), np.float64(-0.0006721533554523155), np.float64(-0.0006751688233169748), np.float64(-0.0006661358875344963), np.float64(-0.0006452157410579126), np.float64(-0.0006127817043967059), np.float64(-0.0005694125637034717), np.float64(-0.0005158822423213151), np.float64(-0.0004531459901034574), np.float64(-0.0003823233369569759), np.float64(-0.000304678114805089), np.float64(-0.0002215959044765464), np.float64(-0.000134559309982916), np.float64(-4.512150141487091e-05), np.float64(4.512150141487075e-05), np.float64(0.00013455930998291582), np.float64(0.00022159590447654652), np.float64(0.00030467811480508857), np.float64(0.00038232333695697546), np.float64(0.00045314599010345746), np.float64(0.000515882242321315), np.float64(0.0005694125637034716), np.float64(0.0006127817043967057), np.float64(0.0006452157410579126), np.float64(0.0006661358875344963), np.float64(0.0006751688233169748), np.float64(0.0006721533554523155), np.float64(0.0006571432950360008), np.float64(0.0006304064969517555), np.float64(0.0005924200799947987), np.float64(0.0005438619126756424), np.float64(0.0004855985166404614), np.float64(0.00041866960357178856), np.float64(0.0003442695215089109), np.float64(0.00026372594167880993), np.float64(0.00017847616617166703), np.float64(9.004147925101187e-05), np.float64(-4.345443761931003e-19)],
        },
        "Q2.xy.y90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(9.004147925101168e-05), np.float64(0.00017847616617166684), np.float64(0.00026372594167880977), np.float64(0.0003442695215089108), np.float64(0.000418669603571789), np.float64(0.0004855985166404616), np.float64(0.0005438619126756426), np.float64(0.0005924200799947992), np.float64(0.0006304064969517561), np.float64(0.0006571432950360019), np.float64(0.0006721533554523168), np.float64(0.0006751688233169762), np.float64(0.0006661358875344979), np.float64(0.0006452157410579144), np.float64(0.0006127817043967078), np.float64(0.0005694125637034739), np.float64(0.0005158822423213174), np.float64(0.00045314599010345984), np.float64(0.00038232333695697844), np.float64(0.00030467811480509166), np.float64(0.0002215959044765491), np.float64(0.00013455930998291875), np.float64(4.51215014148737e-05), np.float64(-4.5121501414867957e-05), np.float64(-0.00013455930998291306), np.float64(-0.00022159590447654381), np.float64(-0.0003046781148050859), np.float64(-0.0003823233369569729), np.float64(-0.000453145990103455), np.float64(-0.0005158822423213127), np.float64(-0.0005694125637034695), np.float64(-0.0006127817043967038), np.float64(-0.0006452157410579108), np.float64(-0.0006661358875344947), np.float64(-0.0006751688233169734), np.float64(-0.0006721533554523142), np.float64(-0.0006571432950359998), np.float64(-0.0006304064969517546), np.float64(-0.000592420079994798), np.float64(-0.0005438619126756419), np.float64(-0.00048559851664046094), np.float64(-0.00041866960357178824), np.float64(-0.0003442695215089107), np.float64(-0.0002637259416788098), np.float64(-0.00017847616617166698), np.float64(-9.004147925101186e-05), np.float64(4.345443761931003e-19)],
        },
        "Q2.xy.y90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00020350073609201266), np.float64(0.0008103714689114706), np.float64(0.0018097825758541727), np.float64(0.003183899542040239), np.float64(0.004908201217654644), np.float64(0.006951917398446584), np.float64(0.00927857792075329), np.float64(0.011846663472434592), np.float64(0.014610346505981657), np.float64(0.017520309032187965), np.float64(0.020524622700835087), np.float64(0.0235696754633325), np.float64(0.026601128280994788), np.float64(0.02956488480647432), np.float64(0.03240805673436122), np.float64(0.03507990759424636), np.float64(0.03753275814423776), np.float64(0.03972283720816173), np.float64(0.04161106277323857), np.float64(0.043163739409526634), np.float64(0.04435315956566775), np.float64(0.0451580980107977)] + [0.045564190599293786] * 2 + [np.float64(0.0451580980107977), np.float64(0.04435315956566775), np.float64(0.043163739409526634), np.float64(0.04161106277323858), np.float64(0.03972283720816172), np.float64(0.03753275814423777), np.float64(0.03507990759424637), np.float64(0.03240805673436123), np.float64(0.029564884806474324), np.float64(0.026601128280994788), np.float64(0.0235696754633325), np.float64(0.020524622700835087), np.float64(0.01752030903218797), np.float64(0.01461034650598167), np.float64(0.011846663472434606), np.float64(0.009278577920753303), np.float64(0.0069519173984465945), np.float64(0.004908201217654639), np.float64(0.0031838995420402443), np.float64(0.0018097825758541751), np.float64(0.0008103714689114731), np.float64(0.0002035007360920152), np.float64(-2.660816896961818e-35)],
        },
        "Q2.xy.-x90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.00020350073609201266), np.float64(-0.0008103714689114706), np.float64(-0.0018097825758541727), np.float64(-0.003183899542040239), np.float64(-0.004908201217654644), np.float64(-0.006951917398446584), np.float64(-0.00927857792075329), np.float64(-0.011846663472434592), np.float64(-0.014610346505981657), np.float64(-0.017520309032187965), np.float64(-0.020524622700835087), np.float64(-0.0235696754633325), np.float64(-0.026601128280994788), np.float64(-0.02956488480647432), np.float64(-0.03240805673436122), np.float64(-0.03507990759424636), np.float64(-0.03753275814423776), np.float64(-0.03972283720816173), np.float64(-0.04161106277323857), np.float64(-0.043163739409526634), np.float64(-0.04435315956566775), np.float64(-0.0451580980107977)] + [-0.045564190599293786] * 2 + [np.float64(-0.0451580980107977), np.float64(-0.04435315956566775), np.float64(-0.043163739409526634), np.float64(-0.04161106277323858), np.float64(-0.03972283720816172), np.float64(-0.03753275814423777), np.float64(-0.03507990759424637), np.float64(-0.03240805673436123), np.float64(-0.029564884806474324), np.float64(-0.026601128280994788), np.float64(-0.0235696754633325), np.float64(-0.020524622700835087), np.float64(-0.01752030903218797), np.float64(-0.01461034650598167), np.float64(-0.011846663472434606), np.float64(-0.009278577920753303), np.float64(-0.0069519173984465945), np.float64(-0.004908201217654639), np.float64(-0.0031838995420402443), np.float64(-0.0018097825758541751), np.float64(-0.0008103714689114731), np.float64(-0.0002035007360920152), np.float64(5.321633793923636e-35)],
        },
        "Q2.xy.-x90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(9.004147925101169e-05), np.float64(0.0001784761661716669), np.float64(0.0002637259416788099), np.float64(0.00034426952150891095), np.float64(0.00041866960357178927), np.float64(0.00048559851664046203), np.float64(0.0005438619126756432), np.float64(0.0005924200799947998), np.float64(0.0006304064969517571), np.float64(0.000657143295036003), np.float64(0.000672153355452318), np.float64(0.0006751688233169777), np.float64(0.0006661358875344996), np.float64(0.0006452157410579162), np.float64(0.0006127817043967099), np.float64(0.0005694125637034761), np.float64(0.0005158822423213196), np.float64(0.0004531459901034623), np.float64(0.000382323336956981), np.float64(0.0003046781148050943), np.float64(0.0002215959044765518), np.float64(0.00013455930998292152), np.float64(4.512150141487649e-05), np.float64(-4.512150141486517e-05), np.float64(-0.0001345593099829103), np.float64(-0.0002215959044765411), np.float64(-0.00030467811480508326), np.float64(-0.00038232333695697036), np.float64(-0.0004531459901034526), np.float64(-0.0005158822423213104), np.float64(-0.0005694125637034673), np.float64(-0.0006127817043967017), np.float64(-0.000645215741057909), np.float64(-0.000666135887534493), np.float64(-0.0006751688233169719), np.float64(-0.000672153355452313), np.float64(-0.0006571432950359987), np.float64(-0.0006304064969517536), np.float64(-0.0005924200799947973), np.float64(-0.0005438619126756413), np.float64(-0.0004855985166404605), np.float64(-0.00041866960357178797), np.float64(-0.0003442695215089105), np.float64(-0.0002637259416788097), np.float64(-0.00017847616617166692), np.float64(-9.004147925101184e-05), np.float64(4.345443761931003e-19)],
        },
        "Q2.xy.-y90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-9.004147925101165e-05), np.float64(-0.00017847616617166674), np.float64(-0.00026372594167880956), np.float64(-0.00034426952150891035), np.float64(-0.00041866960357178835), np.float64(-0.0004855985166404607), np.float64(-0.0005438619126756415), np.float64(-0.0005924200799947976), np.float64(-0.0006304064969517544), np.float64(-0.0006571432950359998), np.float64(-0.0006721533554523142), np.float64(-0.0006751688233169734), np.float64(-0.0006661358875344947), np.float64(-0.0006452157410579108), np.float64(-0.0006127817043967039), np.float64(-0.0005694125637034696), np.float64(-0.0005158822423213128), np.float64(-0.00045314599010345496), np.float64(-0.00038232333695697334), np.float64(-0.00030467811480508635), np.float64(-0.00022159590447654368), np.float64(-0.00013455930998291322), np.float64(-4.512150141486812e-05), np.float64(4.512150141487354e-05), np.float64(0.0001345593099829186), np.float64(0.00022159590447654923), np.float64(0.00030467811480509123), np.float64(0.000382323336956978), np.float64(0.0004531459901034599), np.float64(0.0005158822423213173), np.float64(0.0005694125637034738), np.float64(0.0006127817043967077), np.float64(0.0006452157410579144), np.float64(0.0006661358875344979), np.float64(0.0006751688233169762), np.float64(0.0006721533554523168), np.float64(0.0006571432950360019), np.float64(0.0006304064969517564), np.float64(0.0005924200799947995), np.float64(0.0005438619126756429), np.float64(0.0004855985166404618), np.float64(0.0004186696035717889), np.float64(0.0003442695215089111), np.float64(0.00026372594167881004), np.float64(0.0001784761661716671), np.float64(9.004147925101188e-05), np.float64(-4.345443761931003e-19)],
        },
        "Q2.xy.-y90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.00020350073609201266), np.float64(-0.0008103714689114706), np.float64(-0.0018097825758541727), np.float64(-0.003183899542040239), np.float64(-0.004908201217654644), np.float64(-0.006951917398446584), np.float64(-0.00927857792075329), np.float64(-0.011846663472434592), np.float64(-0.014610346505981657), np.float64(-0.017520309032187965), np.float64(-0.020524622700835087), np.float64(-0.0235696754633325), np.float64(-0.026601128280994788), np.float64(-0.02956488480647432), np.float64(-0.03240805673436122), np.float64(-0.03507990759424636), np.float64(-0.03753275814423776), np.float64(-0.03972283720816173), np.float64(-0.04161106277323857), np.float64(-0.043163739409526634), np.float64(-0.04435315956566775), np.float64(-0.0451580980107977)] + [-0.045564190599293786] * 2 + [np.float64(-0.0451580980107977), np.float64(-0.04435315956566775), np.float64(-0.043163739409526634), np.float64(-0.04161106277323858), np.float64(-0.03972283720816172), np.float64(-0.03753275814423777), np.float64(-0.03507990759424637), np.float64(-0.03240805673436123), np.float64(-0.029564884806474324), np.float64(-0.026601128280994788), np.float64(-0.0235696754633325), np.float64(-0.020524622700835087), np.float64(-0.01752030903218797), np.float64(-0.01461034650598167), np.float64(-0.011846663472434606), np.float64(-0.009278577920753303), np.float64(-0.0069519173984465945), np.float64(-0.004908201217654639), np.float64(-0.0031838995420402443), np.float64(-0.0018097825758541751), np.float64(-0.0008103714689114731), np.float64(-0.0002035007360920152), np.float64(-2.660816896961818e-35)],
        },
        "Q2.xy.x180_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0004070014721840253), np.float64(0.0016207429378229412), np.float64(0.0036195651517083455), np.float64(0.006367799084080478), np.float64(0.009816402435309289), np.float64(0.013903834796893168), np.float64(0.01855715584150658), np.float64(0.023693326944869184), np.float64(0.029220693011963315), np.float64(0.03504061806437593), np.float64(0.041049245401670174), np.float64(0.047139350926665), np.float64(0.053202256561989576), np.float64(0.05912976961294864), np.float64(0.06481611346872244), np.float64(0.07015981518849272), np.float64(0.07506551628847552), np.float64(0.07944567441632346), np.float64(0.08322212554647714), np.float64(0.08632747881905327), np.float64(0.0887063191313355), np.float64(0.0903161960215954)] + [0.09112838119858757] * 2 + [np.float64(0.0903161960215954), np.float64(0.0887063191313355), np.float64(0.08632747881905327), np.float64(0.08322212554647716), np.float64(0.07944567441632344), np.float64(0.07506551628847553), np.float64(0.07015981518849274), np.float64(0.06481611346872246), np.float64(0.05912976961294865), np.float64(0.053202256561989576), np.float64(0.047139350926665), np.float64(0.041049245401670174), np.float64(0.03504061806437594), np.float64(0.02922069301196334), np.float64(0.02369332694486921), np.float64(0.018557155841506606), np.float64(0.013903834796893189), np.float64(0.009816402435309278), np.float64(0.006367799084080489), np.float64(0.0036195651517083502), np.float64(0.0016207429378229461), np.float64(0.0004070014721840304), np.float64(0.0)],
        },
        "Q2.xy.x180_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.00018008295850202333), np.float64(-0.0003569523323433336), np.float64(-0.0005274518833576193), np.float64(-0.0006885390430178211), np.float64(-0.0008373392071435773), np.float64(-0.0009711970332809223), np.float64(-0.0010877238253512841), np.float64(-0.0011848401599895968), np.float64(-0.0012608129939035105), np.float64(-0.0013142865900720017), np.float64(-0.001344306710904631), np.float64(-0.0013503376466339496), np.float64(-0.0013322717750689926), np.float64(-0.0012904314821158252), np.float64(-0.0012255634087934117), np.float64(-0.0011388251274069435), np.float64(-0.0010317644846426302), np.float64(-0.0009062919802069148), np.float64(-0.0007646466739139518), np.float64(-0.000609356229610178), np.float64(-0.0004431918089530928), np.float64(-0.000269118619965832), np.float64(-9.024300282974182e-05), np.float64(9.02430028297415e-05), np.float64(0.00026911861996583165), np.float64(0.00044319180895309305), np.float64(0.0006093562296101771), np.float64(0.0007646466739139509), np.float64(0.0009062919802069149), np.float64(0.00103176448464263), np.float64(0.0011388251274069433), np.float64(0.0012255634087934115), np.float64(0.0012904314821158252), np.float64(0.0013322717750689926), np.float64(0.0013503376466339496), np.float64(0.001344306710904631), np.float64(0.0013142865900720017), np.float64(0.001260812993903511), np.float64(0.0011848401599895975), np.float64(0.0010877238253512848), np.float64(0.0009711970332809228), np.float64(0.0008373392071435771), np.float64(0.0006885390430178218), np.float64(0.0005274518833576199), np.float64(0.00035695233234333407), np.float64(0.00018008295850202374), np.float64(-8.690887523862006e-19)],
        },
        "Q2.xy.y180_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00018008295850202336), np.float64(0.0003569523323433337), np.float64(0.0005274518833576195), np.float64(0.0006885390430178216), np.float64(0.000837339207143578), np.float64(0.0009711970332809232), np.float64(0.0010877238253512852), np.float64(0.0011848401599895983), np.float64(0.0012608129939035123), np.float64(0.0013142865900720039), np.float64(0.0013443067109046335), np.float64(0.0013503376466339524), np.float64(0.0013322717750689959), np.float64(0.001290431482115829), np.float64(0.0012255634087934156), np.float64(0.0011388251274069478), np.float64(0.0010317644846426347), np.float64(0.0009062919802069197), np.float64(0.0007646466739139569), np.float64(0.0006093562296101833), np.float64(0.0004431918089530982), np.float64(0.0002691186199658375), np.float64(9.02430028297474e-05), np.float64(-9.024300282973591e-05), np.float64(-0.0002691186199658261), np.float64(-0.00044319180895308763), np.float64(-0.0006093562296101718), np.float64(-0.0007646466739139458), np.float64(-0.00090629198020691), np.float64(-0.0010317644846426254), np.float64(-0.001138825127406939), np.float64(-0.0012255634087934076), np.float64(-0.0012904314821158215), np.float64(-0.0013322717750689893), np.float64(-0.0013503376466339468), np.float64(-0.0013443067109046283), np.float64(-0.0013142865900719995), np.float64(-0.0012608129939035092), np.float64(-0.001184840159989596), np.float64(-0.0010877238253512837), np.float64(-0.0009711970332809219), np.float64(-0.0008373392071435765), np.float64(-0.0006885390430178213), np.float64(-0.0005274518833576197), np.float64(-0.00035695233234333396), np.float64(-0.0001800829585020237), np.float64(8.690887523862006e-19)],
        },
        "Q2.xy.y180_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0004070014721840253), np.float64(0.0016207429378229412), np.float64(0.0036195651517083455), np.float64(0.006367799084080478), np.float64(0.009816402435309289), np.float64(0.013903834796893168), np.float64(0.01855715584150658), np.float64(0.023693326944869184), np.float64(0.029220693011963315), np.float64(0.03504061806437593), np.float64(0.041049245401670174), np.float64(0.047139350926665), np.float64(0.053202256561989576), np.float64(0.05912976961294864), np.float64(0.06481611346872244), np.float64(0.07015981518849272), np.float64(0.07506551628847552), np.float64(0.07944567441632346), np.float64(0.08322212554647714), np.float64(0.08632747881905327), np.float64(0.0887063191313355), np.float64(0.0903161960215954)] + [0.09112838119858757] * 2 + [np.float64(0.0903161960215954), np.float64(0.0887063191313355), np.float64(0.08632747881905327), np.float64(0.08322212554647716), np.float64(0.07944567441632344), np.float64(0.07506551628847553), np.float64(0.07015981518849274), np.float64(0.06481611346872246), np.float64(0.05912976961294865), np.float64(0.053202256561989576), np.float64(0.047139350926665), np.float64(0.041049245401670174), np.float64(0.03504061806437594), np.float64(0.02922069301196334), np.float64(0.02369332694486921), np.float64(0.018557155841506606), np.float64(0.013903834796893189), np.float64(0.009816402435309278), np.float64(0.006367799084080489), np.float64(0.0036195651517083502), np.float64(0.0016207429378229461), np.float64(0.0004070014721840304), np.float64(-5.321633793923636e-35)],
        },
        "Q2.resonator.const.wf.I": {
            "type": "constant",
            "sample": 0.125,
        },
        "Q2.resonator.const.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "Q2.resonator.readout.wf.I": {
            "type": "constant",
            "sample": 0.005847747738452112,
        },
        "Q2.resonator.readout.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "Q2.resonator.readout_GEF.wf.I": {
            "type": "constant",
            "sample": 0.005847747738452112,
        },
        "Q2.resonator.readout_GEF.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "Q2.z.z0.wf": {
            "type": "constant",
            "sample": 0,
        },
        "Q2.z.z90.wf": {
            "type": "constant",
            "sample": 0.015151652963859032,
        },
        "Q2.z.-z90.wf": {
            "type": "constant",
            "sample": 0.026243432752055408,
        },
        "Q2.z.z180.wf": {
            "type": "constant",
            "sample": 0.021531188442912404,
        },
        "Q2.z.const.wf": {
            "type": "constant",
            "sample": 0.1,
        },
        "Q3.xy.EF_x180.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0002536138520897308), np.float64(0.001009929663160163), np.float64(0.0022554509596452864), np.float64(0.003967951384502379), np.float64(0.006116871327079975), np.float64(0.008663863260093923), np.float64(0.011563476052160225), np.float64(0.014763966044311364), np.float64(0.01820822041681638), np.float64(0.021834776368802013), np.float64(0.02557891792339039), np.float64(0.02937383078583952), np.float64(0.033151794646215836), np.float64(0.03684539164992929), np.float64(0.04038870947094569), np.float64(0.04371851751880623), np.float64(0.04677539529001225), np.float64(0.049504792728317766), np.float64(0.05185800367177559), np.float64(0.053793035015351154), np.float64(0.05527535607887657), np.float64(0.0562785148078564)] + [0.05678460981100674] * 2 + [np.float64(0.0562785148078564), np.float64(0.05527535607887657), np.float64(0.053793035015351154), np.float64(0.05185800367177561), np.float64(0.04950479272831776), np.float64(0.04677539529001225), np.float64(0.043718517518806246), np.float64(0.040388709470945694), np.float64(0.03684539164992929), np.float64(0.033151794646215836), np.float64(0.02937383078583952), np.float64(0.02557891792339039), np.float64(0.021834776368802017), np.float64(0.018208220416816395), np.float64(0.014763966044311379), np.float64(0.011563476052160241), np.float64(0.008663863260093935), np.float64(0.006116871327079969), np.float64(0.003967951384502385), np.float64(0.0022554509596452894), np.float64(0.001009929663160166), np.float64(0.0002536138520897339), np.float64(0.0)],
        },
        "Q3.xy.EF_x180.wf.Q": {
            "type": "arbitrary",
            "samples": [0.0] * 48,
        },
        "Q3.xy.saturation.wf.I": {
            "type": "constant",
            "sample": 0.021577948205837635,
        },
        "Q3.xy.saturation.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "Q3.xy.x90_Square.wf.I": {
            "type": "constant",
            "sample": 0.05,
        },
        "Q3.xy.x90_Square.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "Q3.xy.y90_Square.wf.I": {
            "type": "constant",
            "sample": -0.05600920201614627,
        },
        "Q3.xy.y90_Square.wf.Q": {
            "type": "constant",
            "sample": 0.11174958295006973,
        },
        "Q3.xy.-x90_Square.wf.I": {
            "type": "constant",
            "sample": -0.125,
        },
        "Q3.xy.-x90_Square.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "Q3.xy.-y90_Square.wf.I": {
            "type": "constant",
            "sample": 0.05600920201614627,
        },
        "Q3.xy.-y90_Square.wf.Q": {
            "type": "constant",
            "sample": -0.11174958295006973,
        },
        "Q3.xy.x180_Square.wf.I": {
            "type": "constant",
            "sample": 0.1,
        },
        "Q3.xy.x180_Square.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "Q3.xy.y180_Square.wf.I": {
            "type": "constant",
            "sample": -0.11201840403229255,
        },
        "Q3.xy.y180_Square.wf.Q": {
            "type": "constant",
            "sample": 0.22349916590013946,
        },
        "Q3.xy.x180_Gaussian.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.001767438451416475), np.float64(0.0038842102493258975), np.float64(0.006388970813891627), np.float64(0.009316715131496756), np.float64(0.0126963800824177), np.float64(0.01654823672787433), np.float64(0.020881197567007848), np.float64(0.025690197005288296), np.float64(0.03095382967200802), np.float64(0.036632446841291966), np.float64(0.04266691249274509), np.float64(0.04897820482029352), np.float64(0.0554680149384456), np.float64(0.062020442551902887), np.float64(0.0685048208053298), np.float64(0.07477962373046708), np.float64(0.08069732569242556), np.float64(0.08611000027784275), np.float64(0.09087537398224087), np.float64(0.09486299537488536), np.float64(0.09796014952087757), np.float64(0.10007714473448281)] + [0.10115162605296818] * 2 + [np.float64(0.10007714473448281), np.float64(0.09796014952087757), np.float64(0.09486299537488536), np.float64(0.09087537398224087), np.float64(0.08611000027784275), np.float64(0.08069732569242556), np.float64(0.07477962373046708), np.float64(0.0685048208053298), np.float64(0.062020442551902887), np.float64(0.0554680149384456), np.float64(0.04897820482029352), np.float64(0.04266691249274509), np.float64(0.036632446841291966), np.float64(0.03095382967200802), np.float64(0.025690197005288296), np.float64(0.020881197567007848), np.float64(0.01654823672787433), np.float64(0.0126963800824177), np.float64(0.009316715131496756), np.float64(0.006388970813891627), np.float64(0.0038842102493258975), np.float64(0.001767438451416475), np.float64(0.0)],
        },
        "Q3.xy.x180_Gaussian.wf.Q": {
            "type": "arbitrary",
            "samples": [0.0] * 48,
        },
        "Q3.xy.x90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0001937516495161977), np.float64(0.0007715490952891161), np.float64(0.0017230815282106588), np.float64(0.0030313688294731204), np.float64(0.00467306458119157), np.float64(0.006618872683784098), np.float64(0.008834070145562891), np.float64(0.011279126715343507), np.float64(0.013910410300713742), np.float64(0.016680965583756393), np.float64(0.019541351939809905), np.float64(0.022440525706586684), np.float64(0.0253267510595359), np.float64(0.028148523238858213), np.float64(0.03085548765316461), np.float64(0.033399338458352607), np.float64(0.03573468057653868), np.float64(0.03781983977229853), np.float64(0.039617606330385455), np.float64(0.04109589906398055), np.float64(0.042228337804231374), np.float64(0.04299471415499019)] + [0.04338135211212192] * 2 + [np.float64(0.04299471415499019), np.float64(0.042228337804231374), np.float64(0.04109589906398055), np.float64(0.03961760633038547), np.float64(0.037819839772298525), np.float64(0.03573468057653869), np.float64(0.03339933845835261), np.float64(0.030855487653164614), np.float64(0.02814852323885822), np.float64(0.0253267510595359), np.float64(0.022440525706586684), np.float64(0.019541351939809905), np.float64(0.016680965583756396), np.float64(0.013910410300713754), np.float64(0.01127912671534352), np.float64(0.008834070145562903), np.float64(0.006618872683784109), np.float64(0.004673064581191565), np.float64(0.003031368829473125), np.float64(0.0017230815282106612), np.float64(0.0007715490952891185), np.float64(0.0001937516495162001), np.float64(0.0)],
        },
        "Q3.xy.x90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.0003714874469124981), np.float64(-0.0007363456915341417), np.float64(-0.0010880638298460053), np.float64(-0.0014203654433375562), np.float64(-0.0017273206018436663), np.float64(-0.002003451683288892), np.float64(-0.002243831121983175), np.float64(-0.0024441693411483226), np.float64(-0.002600891300517232), np.float64(-0.0027112002930121523), np.float64(-0.0027731278520487434), np.float64(-0.002785568878868906), np.float64(-0.0027483013630543013), np.float64(-0.002661990344307525), np.float64(-0.0025281760448028585), np.float64(-0.002349246383885083), np.float64(-0.002128394365592198), np.float64(-0.0018695610994227212), np.float64(-0.0015773654711433221), np.float64(-0.0012570217186628884), np.float64(-0.0009142463838335166), np.float64(-0.000555156300625739), np.float64(-0.00018615944008139708), np.float64(0.00018615944008139638), np.float64(0.0005551563006257384), np.float64(0.000914246383833517), np.float64(0.0012570217186628867), np.float64(0.0015773654711433208), np.float64(0.0018695610994227214), np.float64(0.002128394365592197), np.float64(0.0023492463838850827), np.float64(0.0025281760448028585), np.float64(0.002661990344307525), np.float64(0.0027483013630543013), np.float64(0.002785568878868906), np.float64(0.0027731278520487434), np.float64(0.0027112002930121523), np.float64(0.0026008913005172328), np.float64(0.0024441693411483235), np.float64(0.002243831121983176), np.float64(0.0020034516832888928), np.float64(0.0017273206018436657), np.float64(0.0014203654433375572), np.float64(0.0010880638298460064), np.float64(0.0007363456915341427), np.float64(0.0003714874469124989), np.float64(-1.7928157358692573e-18)],
        },
        "Q3.xy.y90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0003714874469124981), np.float64(0.0007363456915341417), np.float64(0.0010880638298460053), np.float64(0.0014203654433375564), np.float64(0.0017273206018436666), np.float64(0.0020034516832888923), np.float64(0.0022438311219831752), np.float64(0.0024441693411483235), np.float64(0.0026008913005172328), np.float64(0.002711200293012153), np.float64(0.0027731278520487447), np.float64(0.0027855688788689073), np.float64(0.002748301363054303), np.float64(0.002661990344307527), np.float64(0.0025281760448028602), np.float64(0.0023492463838850853), np.float64(0.0021283943655922), np.float64(0.0018695610994227236), np.float64(0.0015773654711433245), np.float64(0.001257021718662891), np.float64(0.0009142463838335192), np.float64(0.0005551563006257416), np.float64(0.00018615944008139974), np.float64(-0.00018615944008139372), np.float64(-0.0005551563006257358), np.float64(-0.0009142463838335144), np.float64(-0.001257021718662884), np.float64(-0.0015773654711433184), np.float64(-0.001869561099422719), np.float64(-0.002128394365592195), np.float64(-0.0023492463838850806), np.float64(-0.0025281760448028568), np.float64(-0.0026619903443075234), np.float64(-0.0027483013630542996), np.float64(-0.0027855688788689047), np.float64(-0.002773127852048742), np.float64(-0.0027112002930121514), np.float64(-0.002600891300517232), np.float64(-0.0024441693411483226), np.float64(-0.0022438311219831757), np.float64(-0.0020034516832888923), np.float64(-0.0017273206018436655), np.float64(-0.001420365443337557), np.float64(-0.0010880638298460064), np.float64(-0.0007363456915341427), np.float64(-0.0003714874469124989), np.float64(1.7928157358692573e-18)],
        },
        "Q3.xy.y90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00019375164951619767), np.float64(0.0007715490952891161), np.float64(0.0017230815282106588), np.float64(0.0030313688294731204), np.float64(0.00467306458119157), np.float64(0.006618872683784098), np.float64(0.008834070145562891), np.float64(0.011279126715343507), np.float64(0.013910410300713742), np.float64(0.016680965583756393), np.float64(0.019541351939809905), np.float64(0.022440525706586684), np.float64(0.0253267510595359), np.float64(0.028148523238858213), np.float64(0.03085548765316461), np.float64(0.033399338458352607), np.float64(0.03573468057653868), np.float64(0.03781983977229853), np.float64(0.039617606330385455), np.float64(0.04109589906398055), np.float64(0.042228337804231374), np.float64(0.04299471415499019)] + [0.04338135211212192] * 2 + [np.float64(0.04299471415499019), np.float64(0.042228337804231374), np.float64(0.04109589906398055), np.float64(0.03961760633038547), np.float64(0.037819839772298525), np.float64(0.03573468057653869), np.float64(0.03339933845835261), np.float64(0.030855487653164614), np.float64(0.02814852323885822), np.float64(0.0253267510595359), np.float64(0.022440525706586684), np.float64(0.019541351939809905), np.float64(0.016680965583756396), np.float64(0.013910410300713754), np.float64(0.01127912671534352), np.float64(0.008834070145562903), np.float64(0.006618872683784109), np.float64(0.004673064581191565), np.float64(0.003031368829473125), np.float64(0.0017230815282106612), np.float64(0.0007715490952891185), np.float64(0.00019375164951620014), np.float64(-1.0977830261966464e-34)],
        },
        "Q3.xy.-x90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.00019375164951619764), np.float64(-0.000771549095289116), np.float64(-0.0017230815282106586), np.float64(-0.0030313688294731204), np.float64(-0.00467306458119157), np.float64(-0.006618872683784098), np.float64(-0.008834070145562891), np.float64(-0.011279126715343507), np.float64(-0.013910410300713742), np.float64(-0.016680965583756393), np.float64(-0.019541351939809905), np.float64(-0.022440525706586684), np.float64(-0.0253267510595359), np.float64(-0.028148523238858213), np.float64(-0.03085548765316461), np.float64(-0.033399338458352607), np.float64(-0.03573468057653868), np.float64(-0.03781983977229853), np.float64(-0.039617606330385455), np.float64(-0.04109589906398055), np.float64(-0.042228337804231374), np.float64(-0.04299471415499019)] + [-0.04338135211212192] * 2 + [np.float64(-0.04299471415499019), np.float64(-0.042228337804231374), np.float64(-0.04109589906398055), np.float64(-0.03961760633038547), np.float64(-0.037819839772298525), np.float64(-0.03573468057653869), np.float64(-0.03339933845835261), np.float64(-0.030855487653164614), np.float64(-0.02814852323885822), np.float64(-0.0253267510595359), np.float64(-0.022440525706586684), np.float64(-0.019541351939809905), np.float64(-0.016680965583756396), np.float64(-0.013910410300713754), np.float64(-0.01127912671534352), np.float64(-0.008834070145562903), np.float64(-0.006618872683784109), np.float64(-0.004673064581191565), np.float64(-0.003031368829473125), np.float64(-0.0017230815282106614), np.float64(-0.0007715490952891186), np.float64(-0.00019375164951620016), np.float64(2.1955660523932928e-34)],
        },
        "Q3.xy.-x90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0003714874469124981), np.float64(0.0007363456915341418), np.float64(0.0010880638298460055), np.float64(0.0014203654433375566), np.float64(0.001727320601843667), np.float64(0.0020034516832888928), np.float64(0.0022438311219831757), np.float64(0.002444169341148324), np.float64(0.0026008913005172336), np.float64(0.0027112002930121545), np.float64(0.002773127852048746), np.float64(0.0027855688788689086), np.float64(0.0027483013630543044), np.float64(0.0026619903443075286), np.float64(0.0025281760448028624), np.float64(0.002349246383885087), np.float64(0.0021283943655922024), np.float64(0.0018695610994227257), np.float64(0.0015773654711433269), np.float64(0.0012570217186628934), np.float64(0.0009142463838335218), np.float64(0.0005551563006257444), np.float64(0.0001861594400814024), np.float64(-0.00018615944008139107), np.float64(-0.0005551563006257331), np.float64(-0.0009142463838335118), np.float64(-0.0012570217186628817), np.float64(-0.001577365471143316), np.float64(-0.0018695610994227169), np.float64(-0.002128394365592193), np.float64(-0.002349246383885079), np.float64(-0.0025281760448028546), np.float64(-0.0026619903443075217), np.float64(-0.0027483013630542983), np.float64(-0.0027855688788689034), np.float64(-0.002773127852048741), np.float64(-0.00271120029301215), np.float64(-0.002600891300517231), np.float64(-0.002444169341148322), np.float64(-0.0022438311219831752), np.float64(-0.002003451683288892), np.float64(-0.001727320601843665), np.float64(-0.0014203654433375568), np.float64(-0.0010880638298460062), np.float64(-0.0007363456915341426), np.float64(-0.0003714874469124989), np.float64(1.7928157358692573e-18)],
        },
        "Q3.xy.-y90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.0003714874469124981), np.float64(-0.0007363456915341417), np.float64(-0.0010880638298460053), np.float64(-0.001420365443337556), np.float64(-0.0017273206018436661), np.float64(-0.0020034516832888915), np.float64(-0.0022438311219831744), np.float64(-0.0024441693411483218), np.float64(-0.002600891300517231), np.float64(-0.0027112002930121514), np.float64(-0.002773127852048742), np.float64(-0.0027855688788689047), np.float64(-0.0027483013630542996), np.float64(-0.0026619903443075234), np.float64(-0.0025281760448028568), np.float64(-0.002349246383885081), np.float64(-0.002128394365592196), np.float64(-0.0018695610994227188), np.float64(-0.0015773654711433197), np.float64(-0.0012570217186628858), np.float64(-0.000914246383833514), np.float64(-0.0005551563006257364), np.float64(-0.00018615944008139443), np.float64(0.00018615944008139903), np.float64(0.000555156300625741), np.float64(0.0009142463838335196), np.float64(0.0012570217186628893), np.float64(0.0015773654711433232), np.float64(0.0018695610994227238), np.float64(0.0021283943655921993), np.float64(0.002349246383885085), np.float64(0.0025281760448028602), np.float64(0.002661990344307527), np.float64(0.002748301363054303), np.float64(0.0027855688788689073), np.float64(0.0027731278520487447), np.float64(0.002711200293012153), np.float64(0.0026008913005172336), np.float64(0.0024441693411483244), np.float64(0.0022438311219831765), np.float64(0.002003451683288893), np.float64(0.001727320601843666), np.float64(0.0014203654433375575), np.float64(0.0010880638298460064), np.float64(0.0007363456915341427), np.float64(0.0003714874469124989), np.float64(-1.7928157358692573e-18)],
        },
        "Q3.xy.-y90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.00019375164951619773), np.float64(-0.0007715490952891161), np.float64(-0.0017230815282106588), np.float64(-0.0030313688294731204), np.float64(-0.00467306458119157), np.float64(-0.006618872683784098), np.float64(-0.008834070145562891), np.float64(-0.011279126715343507), np.float64(-0.013910410300713742), np.float64(-0.016680965583756393), np.float64(-0.019541351939809905), np.float64(-0.022440525706586684), np.float64(-0.0253267510595359), np.float64(-0.028148523238858213), np.float64(-0.03085548765316461), np.float64(-0.033399338458352607), np.float64(-0.03573468057653868), np.float64(-0.03781983977229853), np.float64(-0.039617606330385455), np.float64(-0.04109589906398055), np.float64(-0.042228337804231374), np.float64(-0.04299471415499019)] + [-0.04338135211212192] * 2 + [np.float64(-0.04299471415499019), np.float64(-0.042228337804231374), np.float64(-0.04109589906398055), np.float64(-0.03961760633038547), np.float64(-0.037819839772298525), np.float64(-0.03573468057653869), np.float64(-0.03339933845835261), np.float64(-0.030855487653164614), np.float64(-0.02814852323885822), np.float64(-0.0253267510595359), np.float64(-0.022440525706586684), np.float64(-0.019541351939809905), np.float64(-0.016680965583756396), np.float64(-0.013910410300713754), np.float64(-0.01127912671534352), np.float64(-0.008834070145562903), np.float64(-0.006618872683784109), np.float64(-0.004673064581191565), np.float64(-0.003031368829473125), np.float64(-0.0017230815282106612), np.float64(-0.0007715490952891185), np.float64(-0.00019375164951620008), np.float64(-1.0977830261966464e-34)],
        },
        "Q3.xy.x180_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0003875032990323954), np.float64(0.0015430981905782321), np.float64(0.0034461630564213176), np.float64(0.006062737658946241), np.float64(0.00934612916238314), np.float64(0.013237745367568197), np.float64(0.017668140291125782), np.float64(0.022558253430687014), np.float64(0.027820820601427484), np.float64(0.033361931167512786), np.float64(0.03908270387961981), np.float64(0.04488105141317337), np.float64(0.0506535021190718), np.float64(0.056297046477716425), np.float64(0.06171097530632922), np.float64(0.06679867691670521), np.float64(0.07146936115307737), np.float64(0.07563967954459706), np.float64(0.07923521266077091), np.float64(0.0821917981279611), np.float64(0.08445667560846275), np.float64(0.08598942830998038)] + [0.08676270422424384] * 2 + [np.float64(0.08598942830998038), np.float64(0.08445667560846275), np.float64(0.0821917981279611), np.float64(0.07923521266077094), np.float64(0.07563967954459705), np.float64(0.07146936115307738), np.float64(0.06679867691670523), np.float64(0.06171097530632923), np.float64(0.05629704647771644), np.float64(0.0506535021190718), np.float64(0.04488105141317337), np.float64(0.03908270387961981), np.float64(0.03336193116751279), np.float64(0.027820820601427508), np.float64(0.02255825343068704), np.float64(0.017668140291125806), np.float64(0.013237745367568218), np.float64(0.00934612916238313), np.float64(0.00606273765894625), np.float64(0.0034461630564213224), np.float64(0.001543098190578237), np.float64(0.0003875032990324002), np.float64(0.0)],
        },
        "Q3.xy.x180_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.0007429748938249962), np.float64(-0.0014726913830682834), np.float64(-0.0021761276596920106), np.float64(-0.0028407308866751123), np.float64(-0.0034546412036873327), np.float64(-0.004006903366577784), np.float64(-0.00448766224396635), np.float64(-0.004888338682296645), np.float64(-0.005201782601034464), np.float64(-0.005422400586024305), np.float64(-0.005546255704097487), np.float64(-0.005571137757737812), np.float64(-0.005496602726108603), np.float64(-0.00532398068861505), np.float64(-0.005056352089605717), np.float64(-0.004698492767770166), np.float64(-0.004256788731184396), np.float64(-0.0037391221988454424), np.float64(-0.0031547309422866442), np.float64(-0.002514043437325777), np.float64(-0.0018284927676670332), np.float64(-0.001110312601251478), np.float64(-0.00037231888016279416), np.float64(0.00037231888016279276), np.float64(0.0011103126012514768), np.float64(0.001828492767667034), np.float64(0.0025140434373257733), np.float64(0.0031547309422866416), np.float64(0.003739122198845443), np.float64(0.004256788731184394), np.float64(0.0046984927677701654), np.float64(0.005056352089605717), np.float64(0.00532398068861505), np.float64(0.005496602726108603), np.float64(0.005571137757737812), np.float64(0.005546255704097487), np.float64(0.005422400586024305), np.float64(0.0052017826010344655), np.float64(0.004888338682296647), np.float64(0.004487662243966352), np.float64(0.0040069033665777855), np.float64(0.0034546412036873314), np.float64(0.0028407308866751145), np.float64(0.0021761276596920127), np.float64(0.0014726913830682854), np.float64(0.0007429748938249978), np.float64(-3.5856314717385146e-18)],
        },
        "Q3.xy.y180_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0007429748938249962), np.float64(0.0014726913830682834), np.float64(0.0021761276596920106), np.float64(0.0028407308866751128), np.float64(0.003454641203687333), np.float64(0.004006903366577785), np.float64(0.0044876622439663505), np.float64(0.004888338682296647), np.float64(0.0052017826010344655), np.float64(0.005422400586024306), np.float64(0.0055462557040974894), np.float64(0.005571137757737815), np.float64(0.005496602726108606), np.float64(0.005323980688615054), np.float64(0.0050563520896057205), np.float64(0.004698492767770171), np.float64(0.0042567887311844), np.float64(0.003739122198845447), np.float64(0.003154730942286649), np.float64(0.002514043437325782), np.float64(0.0018284927676670384), np.float64(0.0011103126012514833), np.float64(0.0003723188801627995), np.float64(-0.00037231888016278744), np.float64(-0.0011103126012514716), np.float64(-0.0018284927676670288), np.float64(-0.002514043437325768), np.float64(-0.003154730942286637), np.float64(-0.003739122198845438), np.float64(-0.00425678873118439), np.float64(-0.004698492767770161), np.float64(-0.0050563520896057135), np.float64(-0.005323980688615047), np.float64(-0.005496602726108599), np.float64(-0.0055711377577378094), np.float64(-0.005546255704097484), np.float64(-0.005422400586024303), np.float64(-0.005201782601034464), np.float64(-0.004888338682296645), np.float64(-0.004487662243966351), np.float64(-0.004006903366577785), np.float64(-0.003454641203687331), np.float64(-0.002840730886675114), np.float64(-0.0021761276596920127), np.float64(-0.0014726913830682854), np.float64(-0.0007429748938249978), np.float64(3.5856314717385146e-18)],
        },
        "Q3.xy.y180_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00038750329903239534), np.float64(0.0015430981905782321), np.float64(0.0034461630564213176), np.float64(0.006062737658946241), np.float64(0.00934612916238314), np.float64(0.013237745367568197), np.float64(0.017668140291125782), np.float64(0.022558253430687014), np.float64(0.027820820601427484), np.float64(0.033361931167512786), np.float64(0.03908270387961981), np.float64(0.04488105141317337), np.float64(0.0506535021190718), np.float64(0.056297046477716425), np.float64(0.06171097530632922), np.float64(0.06679867691670521), np.float64(0.07146936115307737), np.float64(0.07563967954459706), np.float64(0.07923521266077091), np.float64(0.0821917981279611), np.float64(0.08445667560846275), np.float64(0.08598942830998038)] + [0.08676270422424384] * 2 + [np.float64(0.08598942830998038), np.float64(0.08445667560846275), np.float64(0.0821917981279611), np.float64(0.07923521266077094), np.float64(0.07563967954459705), np.float64(0.07146936115307738), np.float64(0.06679867691670523), np.float64(0.06171097530632923), np.float64(0.05629704647771644), np.float64(0.0506535021190718), np.float64(0.04488105141317337), np.float64(0.03908270387961981), np.float64(0.03336193116751279), np.float64(0.027820820601427508), np.float64(0.02255825343068704), np.float64(0.017668140291125806), np.float64(0.013237745367568218), np.float64(0.00934612916238313), np.float64(0.00606273765894625), np.float64(0.0034461630564213224), np.float64(0.001543098190578237), np.float64(0.0003875032990324003), np.float64(-2.1955660523932928e-34)],
        },
        "Q3.resonator.const.wf.I": {
            "type": "constant",
            "sample": 0.1,
        },
        "Q3.resonator.const.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "Q3.resonator.readout.wf.I": {
            "type": "constant",
            "sample": 0.0068782982156145025,
        },
        "Q3.resonator.readout.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "Q3.resonator.readout_GEF.wf.I": {
            "type": "constant",
            "sample": 0.004126978929368702,
        },
        "Q3.resonator.readout_GEF.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "Q3.z.z0.wf": {
            "type": "constant",
            "sample": 0,
        },
        "Q3.z.z90.wf": {
            "type": "constant",
            "sample": 0.015400554221216351,
        },
        "Q3.z.-z90.wf": {
            "type": "constant",
            "sample": 0.02680858530237795,
        },
        "Q3.z.z180.wf": {
            "type": "constant",
            "sample": 0.02199856383009539,
        },
        "Q3.z.const.wf": {
            "type": "constant",
            "sample": 0.1,
        },
        "Q4.xy.EF_x180.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0003699900979630336), np.float64(0.0014733579097887628), np.float64(0.0032904138107358832), np.float64(0.005788732395205142), np.float64(0.008923731108870419), np.float64(0.01263946582541686), np.float64(0.0168696291708003), np.float64(0.02153873377990795), np.float64(0.02656345937037714), np.float64(0.03185413959500797), np.float64(0.03731636213985339), np.float64(0.04285265351419817), np.float64(0.04836421846730994), np.float64(0.05375270299202902), np.float64(0.05892194945435625), np.float64(0.06377971252870966), np.float64(0.06823930531794488), np.float64(0.0722211462830883), np.float64(0.07565417937778533), np.float64(0.0784771420451311), np.float64(0.08063965844944955), np.float64(0.08210313843427468)] + [0.08284146616460679] * 2 + [np.float64(0.08210313843427468), np.float64(0.08063965844944955), np.float64(0.0784771420451311), np.float64(0.07565417937778535), np.float64(0.07222114628308829), np.float64(0.06823930531794489), np.float64(0.06377971252870968), np.float64(0.058921949454356255), np.float64(0.053752702992029035), np.float64(0.04836421846730994), np.float64(0.04285265351419817), np.float64(0.03731636213985339), np.float64(0.03185413959500798), np.float64(0.026563459370377164), np.float64(0.021538733779907976), np.float64(0.016869629170800322), np.float64(0.012639465825416878), np.float64(0.00892373110887041), np.float64(0.005788732395205151), np.float64(0.0032904138107358876), np.float64(0.0014733579097887676), np.float64(0.00036999009796303823), np.float64(0.0)],
        },
        "Q4.xy.EF_x180.wf.Q": {
            "type": "arbitrary",
            "samples": [0.0] * 48,
        },
        "Q4.xy.saturation.wf.I": {
            "type": "constant",
            "sample": 0.015,
        },
        "Q4.xy.saturation.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "Q4.xy.x90_Square.wf.I": {
            "type": "constant",
            "sample": 0.05,
        },
        "Q4.xy.x90_Square.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "Q4.xy.y90_Square.wf.I": {
            "type": "constant",
            "sample": -0.05600920201614627,
        },
        "Q4.xy.y90_Square.wf.Q": {
            "type": "constant",
            "sample": 0.11174958295006973,
        },
        "Q4.xy.-x90_Square.wf.I": {
            "type": "constant",
            "sample": -0.125,
        },
        "Q4.xy.-x90_Square.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "Q4.xy.-y90_Square.wf.I": {
            "type": "constant",
            "sample": 0.05600920201614627,
        },
        "Q4.xy.-y90_Square.wf.Q": {
            "type": "constant",
            "sample": -0.11174958295006973,
        },
        "Q4.xy.x180_Square.wf.I": {
            "type": "constant",
            "sample": 0.1,
        },
        "Q4.xy.x180_Square.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "Q4.xy.y180_Square.wf.I": {
            "type": "constant",
            "sample": -0.11201840403229255,
        },
        "Q4.xy.y180_Square.wf.Q": {
            "type": "constant",
            "sample": 0.22349916590013946,
        },
        "Q4.xy.x90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00019595002123940633), np.float64(0.0007803033521864695), np.float64(0.0017426321938068489), np.float64(0.0030657637651238362), np.float64(0.004726086751901711), np.float64(0.006693972651107641), np.float64(0.008934304492250212), np.float64(0.011407103500549793), np.float64(0.014068242519121577), np.float64(0.016870233459135592), np.float64(0.019763074725886905), np.float64(0.02269514349843765), np.float64(0.025614116940079656), np.float64(0.028467905900595055), np.float64(0.03120558444837594), np.float64(0.03377829864488035), np.float64(0.03614013834432294), np.float64(0.03824895646131413), np.float64(0.04006712108659737), np.float64(0.04156218702936139), np.float64(0.04270747480243878), np.float64(0.04348254671838659)] + [0.04387357160050296] * 2 + [np.float64(0.04348254671838659), np.float64(0.04270747480243878), np.float64(0.04156218702936139), np.float64(0.04006712108659738), np.float64(0.038248956461314126), np.float64(0.03614013834432295), np.float64(0.03377829864488036), np.float64(0.031205584448375945), np.float64(0.02846790590059506), np.float64(0.025614116940079656), np.float64(0.02269514349843765), np.float64(0.019763074725886905), np.float64(0.016870233459135596), np.float64(0.01406824251912159), np.float64(0.011407103500549805), np.float64(0.008934304492250224), np.float64(0.006693972651107651), np.float64(0.004726086751901707), np.float64(0.0030657637651238414), np.float64(0.0017426321938068512), np.float64(0.000780303352186472), np.float64(0.00019595002123940877), np.float64(0.0)],
        },
        "Q4.xy.x90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(8.670056978902553e-05), np.float64(0.0001718539658561913), np.float64(0.0002539406238313573), np.float64(0.00033149570535828763), np.float64(0.0004031352381698203), np.float64(0.0004675808131057615), np.float64(0.0005236823973546351), np.float64(0.000570438856816449), np.float64(0.000607015821364426), np.float64(0.0006327605741996831), np.float64(0.0006472136995979705), np.float64(0.000650117281194155), np.float64(0.0006414195045058654), np.float64(0.0006212755815641585), np.float64(0.0005900449811511475), np.float64(0.000548285014071069), np.float64(0.0004967408879257793), np.float64(0.0004363324088674438), np.float64(0.0003681375676359624), np.float64(0.0002933733027886762), np.float64(0.00021337378440298318), np.float64(0.0001295666057797007), np.float64(4.344730800678928e-05), np.float64(-4.344730800678912e-05), np.float64(-0.00012956660577970053), np.float64(-0.0002133737844029833), np.float64(-0.0002933733027886758), np.float64(-0.00036813756763596204), np.float64(-0.0004363324088674439), np.float64(-0.0004967408879257792), np.float64(-0.0005482850140710689), np.float64(-0.0005900449811511474), np.float64(-0.0006212755815641585), np.float64(-0.0006414195045058654), np.float64(-0.000650117281194155), np.float64(-0.0006472136995979705), np.float64(-0.0006327605741996831), np.float64(-0.0006070158213644263), np.float64(-0.0005704388568164492), np.float64(-0.0005236823973546353), np.float64(-0.0004675808131057617), np.float64(-0.0004031352381698202), np.float64(-0.00033149570535828796), np.float64(-0.0002539406238313576), np.float64(-0.00017185396585619154), np.float64(-8.670056978902574e-05), np.float64(4.18420991391422e-19)],
        },
        "Q4.xy.y90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-8.670056978902551e-05), np.float64(-0.00017185396585619125), np.float64(-0.0002539406238313572), np.float64(-0.00033149570535828747), np.float64(-0.00040313523816982), np.float64(-0.00046758081310576104), np.float64(-0.0005236823973546346), np.float64(-0.0005704388568164483), np.float64(-0.0006070158213644252), np.float64(-0.0006327605741996821), np.float64(-0.0006472136995979693), np.float64(-0.0006501172811941535), np.float64(-0.0006414195045058639), np.float64(-0.0006212755815641568), np.float64(-0.0005900449811511455), np.float64(-0.0005482850140710669), np.float64(-0.0004967408879257771), np.float64(-0.0004363324088674415), np.float64(-0.00036813756763596), np.float64(-0.0002933733027886737), np.float64(-0.00021337378440298058), np.float64(-0.00012956660577969804), np.float64(-4.34473080067866e-05), np.float64(4.34473080067918e-05), np.float64(0.0001295666057797032), np.float64(0.0002133737844029859), np.float64(0.00029337330278867834), np.float64(0.0003681375676359645), np.float64(0.00043633240886744624), np.float64(0.0004967408879257814), np.float64(0.0005482850140710709), np.float64(0.0005900449811511493), np.float64(0.0006212755815641602), np.float64(0.0006414195045058669), np.float64(0.0006501172811941564), np.float64(0.0006472136995979717), np.float64(0.0006327605741996842), np.float64(0.0006070158213644271), np.float64(0.0005704388568164499), np.float64(0.0005236823973546359), np.float64(0.00046758081310576213), np.float64(0.00040313523816982045), np.float64(0.0003314957053582881), np.float64(0.0002539406238313577), np.float64(0.0001718539658561916), np.float64(8.670056978902576e-05), np.float64(-4.18420991391422e-19)],
        },
        "Q4.xy.y90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00019595002123940633), np.float64(0.0007803033521864695), np.float64(0.0017426321938068489), np.float64(0.0030657637651238362), np.float64(0.004726086751901711), np.float64(0.006693972651107641), np.float64(0.008934304492250212), np.float64(0.011407103500549793), np.float64(0.014068242519121577), np.float64(0.016870233459135592), np.float64(0.019763074725886905), np.float64(0.02269514349843765), np.float64(0.025614116940079656), np.float64(0.028467905900595055), np.float64(0.03120558444837594), np.float64(0.03377829864488035), np.float64(0.03614013834432294), np.float64(0.03824895646131413), np.float64(0.04006712108659737), np.float64(0.04156218702936139), np.float64(0.04270747480243878), np.float64(0.04348254671838659)] + [0.04387357160050296] * 2 + [np.float64(0.04348254671838659), np.float64(0.04270747480243878), np.float64(0.04156218702936139), np.float64(0.04006712108659738), np.float64(0.038248956461314126), np.float64(0.03614013834432295), np.float64(0.03377829864488036), np.float64(0.031205584448375945), np.float64(0.02846790590059506), np.float64(0.025614116940079656), np.float64(0.02269514349843765), np.float64(0.019763074725886905), np.float64(0.016870233459135596), np.float64(0.01406824251912159), np.float64(0.011407103500549805), np.float64(0.008934304492250224), np.float64(0.006693972651107651), np.float64(0.004726086751901707), np.float64(0.0030657637651238414), np.float64(0.0017426321938068512), np.float64(0.000780303352186472), np.float64(0.00019595002123940877), np.float64(2.562089639017836e-35)],
        },
        "Q4.xy.-x90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.00019595002123940633), np.float64(-0.0007803033521864695), np.float64(-0.0017426321938068489), np.float64(-0.0030657637651238362), np.float64(-0.004726086751901711), np.float64(-0.006693972651107641), np.float64(-0.008934304492250212), np.float64(-0.011407103500549793), np.float64(-0.014068242519121577), np.float64(-0.016870233459135592), np.float64(-0.019763074725886905), np.float64(-0.02269514349843765), np.float64(-0.025614116940079656), np.float64(-0.028467905900595055), np.float64(-0.03120558444837594), np.float64(-0.03377829864488035), np.float64(-0.03614013834432294), np.float64(-0.03824895646131413), np.float64(-0.04006712108659737), np.float64(-0.04156218702936139), np.float64(-0.04270747480243878), np.float64(-0.04348254671838659)] + [-0.04387357160050296] * 2 + [np.float64(-0.04348254671838659), np.float64(-0.04270747480243878), np.float64(-0.04156218702936139), np.float64(-0.04006712108659738), np.float64(-0.038248956461314126), np.float64(-0.03614013834432295), np.float64(-0.03377829864488036), np.float64(-0.031205584448375945), np.float64(-0.02846790590059506), np.float64(-0.025614116940079656), np.float64(-0.02269514349843765), np.float64(-0.019763074725886905), np.float64(-0.016870233459135596), np.float64(-0.01406824251912159), np.float64(-0.011407103500549805), np.float64(-0.008934304492250224), np.float64(-0.006693972651107651), np.float64(-0.004726086751901707), np.float64(-0.0030657637651238414), np.float64(-0.0017426321938068512), np.float64(-0.000780303352186472), np.float64(-0.00019595002123940877), np.float64(-5.124179278035672e-35)],
        },
        "Q4.xy.-x90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-8.67005697890255e-05), np.float64(-0.0001718539658561912), np.float64(-0.0002539406238313571), np.float64(-0.00033149570535828725), np.float64(-0.0004031352381698197), np.float64(-0.00046758081310576067), np.float64(-0.000523682397354634), np.float64(-0.0005704388568164476), np.float64(-0.0006070158213644243), np.float64(-0.0006327605741996811), np.float64(-0.0006472136995979681), np.float64(-0.0006501172811941521), np.float64(-0.0006414195045058623), np.float64(-0.000621275581564155), np.float64(-0.0005900449811511437), np.float64(-0.0005482850140710649), np.float64(-0.0004967408879257749), np.float64(-0.00043633240886743914), np.float64(-0.0003681375676359575), np.float64(-0.00029337330278867113), np.float64(-0.00021337378440297795), np.float64(-0.00012956660577969538), np.float64(-4.344730800678391e-05), np.float64(4.3447308006794494e-05), np.float64(0.00012956660577970584), np.float64(0.00021337378440298852), np.float64(0.0002933733027886809), np.float64(0.000368137567635967), np.float64(0.0004363324088674486), np.float64(0.0004967408879257836), np.float64(0.000548285014071073), np.float64(0.0005900449811511512), np.float64(0.000621275581564162), np.float64(0.0006414195045058686), np.float64(0.0006501172811941578), np.float64(0.0006472136995979729), np.float64(0.0006327605741996852), np.float64(0.000607015821364428), np.float64(0.0005704388568164506), np.float64(0.0005236823973546364), np.float64(0.0004675808131057625), np.float64(0.0004031352381698208), np.float64(0.00033149570535828834), np.float64(0.0002539406238313578), np.float64(0.00017185396585619165), np.float64(8.670056978902577e-05), np.float64(-4.18420991391422e-19)],
        },
        "Q4.xy.-y90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(8.670056978902554e-05), np.float64(0.00017185396585619135), np.float64(0.0002539406238313574), np.float64(0.0003314957053582878), np.float64(0.00040313523816982056), np.float64(0.0004675808131057619), np.float64(0.0005236823973546357), np.float64(0.0005704388568164496), np.float64(0.0006070158213644269), np.float64(0.0006327605741996842), np.float64(0.0006472136995979717), np.float64(0.0006501172811941564), np.float64(0.0006414195045058669), np.float64(0.0006212755815641602), np.float64(0.0005900449811511494), np.float64(0.000548285014071071), np.float64(0.0004967408879257815), np.float64(0.00043633240886744614), np.float64(0.00036813756763596486), np.float64(0.00029337330278867877), np.float64(0.00021337378440298578), np.float64(0.00012956660577970335), np.float64(4.3447308006791966e-05), np.float64(-4.3447308006786437e-05), np.float64(-0.00012956660577969787), np.float64(-0.00021337378440298068), np.float64(-0.00029337330278867324), np.float64(-0.0003681375676359596), np.float64(-0.0004363324088674416), np.float64(-0.000496740887925777), np.float64(-0.0005482850140710668), np.float64(-0.0005900449811511454), np.float64(-0.0006212755815641568), np.float64(-0.0006414195045058639), np.float64(-0.0006501172811941535), np.float64(-0.0006472136995979693), np.float64(-0.0006327605741996821), np.float64(-0.0006070158213644254), np.float64(-0.0005704388568164486), np.float64(-0.0005236823973546348), np.float64(-0.00046758081310576126), np.float64(-0.0004031352381698199), np.float64(-0.0003314957053582878), np.float64(-0.0002539406238313575), np.float64(-0.0001718539658561915), np.float64(-8.670056978902573e-05), np.float64(4.18420991391422e-19)],
        },
        "Q4.xy.-y90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.00019595002123940633), np.float64(-0.0007803033521864695), np.float64(-0.0017426321938068489), np.float64(-0.0030657637651238362), np.float64(-0.004726086751901711), np.float64(-0.006693972651107641), np.float64(-0.008934304492250212), np.float64(-0.011407103500549793), np.float64(-0.014068242519121577), np.float64(-0.016870233459135592), np.float64(-0.019763074725886905), np.float64(-0.02269514349843765), np.float64(-0.025614116940079656), np.float64(-0.028467905900595055), np.float64(-0.03120558444837594), np.float64(-0.03377829864488035), np.float64(-0.03614013834432294), np.float64(-0.03824895646131413), np.float64(-0.04006712108659737), np.float64(-0.04156218702936139), np.float64(-0.04270747480243878), np.float64(-0.04348254671838659)] + [-0.04387357160050296] * 2 + [np.float64(-0.04348254671838659), np.float64(-0.04270747480243878), np.float64(-0.04156218702936139), np.float64(-0.04006712108659738), np.float64(-0.038248956461314126), np.float64(-0.03614013834432295), np.float64(-0.03377829864488036), np.float64(-0.031205584448375945), np.float64(-0.02846790590059506), np.float64(-0.025614116940079656), np.float64(-0.02269514349843765), np.float64(-0.019763074725886905), np.float64(-0.016870233459135596), np.float64(-0.01406824251912159), np.float64(-0.011407103500549805), np.float64(-0.008934304492250224), np.float64(-0.006693972651107651), np.float64(-0.004726086751901707), np.float64(-0.0030657637651238414), np.float64(-0.0017426321938068512), np.float64(-0.000780303352186472), np.float64(-0.00019595002123940877), np.float64(2.562089639017836e-35)],
        },
        "Q4.xy.x180_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00039190004247881266), np.float64(0.001560606704372939), np.float64(0.0034852643876136977), np.float64(0.0061315275302476725), np.float64(0.009452173503803422), np.float64(0.013387945302215282), np.float64(0.017868608984500423), np.float64(0.022814207001099585), np.float64(0.028136485038243154), np.float64(0.033740466918271185), np.float64(0.03952614945177381), np.float64(0.0453902869968753), np.float64(0.05122823388015931), np.float64(0.05693581180119011), np.float64(0.06241116889675188), np.float64(0.0675565972897607), np.float64(0.07228027668864588), np.float64(0.07649791292262827), np.float64(0.08013424217319474), np.float64(0.08312437405872278), np.float64(0.08541494960487755), np.float64(0.08696509343677318)] + [0.08774714320100592] * 2 + [np.float64(0.08696509343677318), np.float64(0.08541494960487755), np.float64(0.08312437405872278), np.float64(0.08013424217319476), np.float64(0.07649791292262825), np.float64(0.0722802766886459), np.float64(0.06755659728976073), np.float64(0.06241116889675189), np.float64(0.05693581180119012), np.float64(0.05122823388015931), np.float64(0.0453902869968753), np.float64(0.03952614945177381), np.float64(0.03374046691827119), np.float64(0.02813648503824318), np.float64(0.02281420700109961), np.float64(0.017868608984500448), np.float64(0.013387945302215301), np.float64(0.009452173503803413), np.float64(0.006131527530247683), np.float64(0.0034852643876137025), np.float64(0.001560606704372944), np.float64(0.00039190004247881754), np.float64(0.0)],
        },
        "Q4.xy.x180_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00017340113957805105), np.float64(0.0003437079317123826), np.float64(0.0005078812476627146), np.float64(0.0006629914107165753), np.float64(0.0008062704763396406), np.float64(0.000935161626211523), np.float64(0.0010473647947092702), np.float64(0.001140877713632898), np.float64(0.001214031642728852), np.float64(0.0012655211483993663), np.float64(0.001294427399195941), np.float64(0.00130023456238831), np.float64(0.0012828390090117308), np.float64(0.001242551163128317), np.float64(0.001180089962302295), np.float64(0.001096570028142138), np.float64(0.0009934817758515586), np.float64(0.0008726648177348876), np.float64(0.0007362751352719248), np.float64(0.0005867466055773524), np.float64(0.00042674756880596636), np.float64(0.0002591332115594014), np.float64(8.689461601357857e-05), np.float64(-8.689461601357824e-05), np.float64(-0.00025913321155940106), np.float64(-0.0004267475688059666), np.float64(-0.0005867466055773516), np.float64(-0.0007362751352719241), np.float64(-0.0008726648177348878), np.float64(-0.0009934817758515584), np.float64(-0.0010965700281421378), np.float64(-0.0011800899623022948), np.float64(-0.001242551163128317), np.float64(-0.0012828390090117308), np.float64(-0.00130023456238831), np.float64(-0.001294427399195941), np.float64(-0.0012655211483993663), np.float64(-0.0012140316427288525), np.float64(-0.0011408777136328984), np.float64(-0.0010473647947092707), np.float64(-0.0009351616262115234), np.float64(-0.0008062704763396404), np.float64(-0.0006629914107165759), np.float64(-0.0005078812476627152), np.float64(-0.0003437079317123831), np.float64(-0.00017340113957805148), np.float64(8.36841982782844e-19)],
        },
        "Q4.xy.y180_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.00017340113957805102), np.float64(-0.0003437079317123825), np.float64(-0.0005078812476627144), np.float64(-0.0006629914107165749), np.float64(-0.00080627047633964), np.float64(-0.0009351616262115221), np.float64(-0.0010473647947092692), np.float64(-0.0011408777136328967), np.float64(-0.0012140316427288504), np.float64(-0.0012655211483993641), np.float64(-0.0012944273991959386), np.float64(-0.001300234562388307), np.float64(-0.0012828390090117278), np.float64(-0.0012425511631283135), np.float64(-0.001180089962302291), np.float64(-0.0010965700281421339), np.float64(-0.0009934817758515543), np.float64(-0.000872664817734883), np.float64(-0.00073627513527192), np.float64(-0.0005867466055773474), np.float64(-0.00042674756880596115), np.float64(-0.0002591332115593961), np.float64(-8.68946160135732e-05), np.float64(8.68946160135836e-05), np.float64(0.0002591332115594064), np.float64(0.0004267475688059718), np.float64(0.0005867466055773567), np.float64(0.000736275135271929), np.float64(0.0008726648177348925), np.float64(0.0009934817758515627), np.float64(0.0010965700281421419), np.float64(0.0011800899623022987), np.float64(0.0012425511631283205), np.float64(0.0012828390090117339), np.float64(0.0013002345623883127), np.float64(0.0012944273991959433), np.float64(0.0012655211483993685), np.float64(0.0012140316427288543), np.float64(0.0011408777136328997), np.float64(0.0010473647947092718), np.float64(0.0009351616262115243), np.float64(0.0008062704763396409), np.float64(0.0006629914107165762), np.float64(0.0005078812476627154), np.float64(0.0003437079317123832), np.float64(0.0001734011395780515), np.float64(-8.36841982782844e-19)],
        },
        "Q4.xy.y180_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00039190004247881266), np.float64(0.001560606704372939), np.float64(0.0034852643876136977), np.float64(0.0061315275302476725), np.float64(0.009452173503803422), np.float64(0.013387945302215282), np.float64(0.017868608984500423), np.float64(0.022814207001099585), np.float64(0.028136485038243154), np.float64(0.033740466918271185), np.float64(0.03952614945177381), np.float64(0.0453902869968753), np.float64(0.05122823388015931), np.float64(0.05693581180119011), np.float64(0.06241116889675188), np.float64(0.0675565972897607), np.float64(0.07228027668864588), np.float64(0.07649791292262827), np.float64(0.08013424217319474), np.float64(0.08312437405872278), np.float64(0.08541494960487755), np.float64(0.08696509343677318)] + [0.08774714320100592] * 2 + [np.float64(0.08696509343677318), np.float64(0.08541494960487755), np.float64(0.08312437405872278), np.float64(0.08013424217319476), np.float64(0.07649791292262825), np.float64(0.0722802766886459), np.float64(0.06755659728976073), np.float64(0.06241116889675189), np.float64(0.05693581180119012), np.float64(0.05122823388015931), np.float64(0.0453902869968753), np.float64(0.03952614945177381), np.float64(0.03374046691827119), np.float64(0.02813648503824318), np.float64(0.02281420700109961), np.float64(0.017868608984500448), np.float64(0.013387945302215301), np.float64(0.009452173503803413), np.float64(0.006131527530247683), np.float64(0.0034852643876137025), np.float64(0.001560606704372944), np.float64(0.00039190004247881754), np.float64(5.124179278035672e-35)],
        },
        "Q4.resonator.const.wf.I": {
            "type": "constant",
            "sample": 0.125,
        },
        "Q4.resonator.const.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "Q4.resonator.readout.wf.I": {
            "type": "constant",
            "sample": 0.0056507709725253045,
        },
        "Q4.resonator.readout.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "Q4.resonator.readout_GEF.wf.I": {
            "type": "constant",
            "sample": 0.0033904625835151827,
        },
        "Q4.resonator.readout_GEF.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "Q4.z.z0.wf": {
            "type": "constant",
            "sample": 0,
        },
        "Q4.z.z90.wf": {
            "type": "constant",
            "sample": 0.017537318992028202,
        },
        "Q4.z.-z90.wf": {
            "type": "constant",
            "sample": 0.03037552752273545,
        },
        "Q4.z.z180.wf": {
            "type": "constant",
            "sample": 0.02467750679435859,
        },
        "Q4.z.const.wf": {
            "type": "constant",
            "sample": 0.1,
        },
        "Q5.xy.saturation.wf.I": {
            "type": "constant",
            "sample": 0.021577948205837635,
        },
        "Q5.xy.saturation.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "Q5.xy.x90_Square.wf.I": {
            "type": "constant",
            "sample": 0.05,
        },
        "Q5.xy.x90_Square.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "Q5.xy.y90_Square.wf.I": {
            "type": "constant",
            "sample": -0.05600920201614627,
        },
        "Q5.xy.y90_Square.wf.Q": {
            "type": "constant",
            "sample": 0.11174958295006973,
        },
        "Q5.xy.-x90_Square.wf.I": {
            "type": "constant",
            "sample": -0.125,
        },
        "Q5.xy.-x90_Square.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "Q5.xy.-y90_Square.wf.I": {
            "type": "constant",
            "sample": 0.05600920201614627,
        },
        "Q5.xy.-y90_Square.wf.Q": {
            "type": "constant",
            "sample": -0.11174958295006973,
        },
        "Q5.xy.x180_Square.wf.I": {
            "type": "constant",
            "sample": 0.1,
        },
        "Q5.xy.x180_Square.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "Q5.xy.y180_Square.wf.I": {
            "type": "constant",
            "sample": -0.11201840403229255,
        },
        "Q5.xy.y180_Square.wf.Q": {
            "type": "constant",
            "sample": 0.22349916590013946,
        },
        "Q5.xy.x90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00017805196945038323), np.float64(0.0007090305361885646), np.float64(0.0015834603751119828), np.float64(0.0027857372650294233), np.float64(0.004294406546357841), np.float64(0.006082545980030891), np.float64(0.008118246175492866), np.float64(0.01036518001452912), np.float64(0.012783250909551198), np.float64(0.01532930832815226), np.float64(0.017957917815380163), np.float64(0.020622171772662404), np.float64(0.023274526525013935), np.float64(0.025867650739043582), np.float64(0.02835527005171975), np.float64(0.03069299283747492), np.float64(0.03283910237781563), np.float64(0.03475530129715221), np.float64(0.03640739498037349), np.float64(0.03776590177656359), np.float64(0.038806579099760846), np.float64(0.03951085603847872)] + [0.03986616475406115] * 2 + [np.float64(0.03951085603847872), np.float64(0.038806579099760846), np.float64(0.03776590177656359), np.float64(0.0364073949803735), np.float64(0.03475530129715221), np.float64(0.032839102377815635), np.float64(0.030692992837474932), np.float64(0.028355270051719752), np.float64(0.02586765073904359), np.float64(0.023274526525013935), np.float64(0.020622171772662404), np.float64(0.017957917815380163), np.float64(0.015329308328152262), np.float64(0.01278325090955121), np.float64(0.010365180014529133), np.float64(0.008118246175492878), np.float64(0.006082545980030899), np.float64(0.0042944065463578355), np.float64(0.0027857372650294276), np.float64(0.0015834603751119852), np.float64(0.0007090305361885669), np.float64(0.00017805196945038543), np.float64(0.0)],
        },
        "Q5.xy.x90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-5.252089999196035e-05), np.float64(-0.00010410456327932096), np.float64(-0.0001538304781686792), np.float64(-0.00020081128453080564), np.float64(-0.00024420860876317224), np.float64(-0.0002832480245867507), np.float64(-0.0003172328727013083), np.float64(-0.0003455566926871248), np.float64(-0.0003677140453055495), np.float64(-0.0003833095320741892), np.float64(-0.00039206485116219364), np.float64(-0.00039382376369301997), np.float64(-0.0003885548818308862), np.float64(-0.0003763522288974442), np.float64(-0.0003574335615233775), np.float64(-0.00033213648377616785), np.float64(-0.00030091242260751313), np.float64(-0.0002643185721286797), np.float64(-0.00022300795046838683), np.float64(-0.0001777177466488291), np.float64(-0.00012925616543011124), np.float64(-7.848800487715797e-05), np.float64(-2.631922401775631e-05), np.float64(2.6319224017756212e-05), np.float64(7.848800487715788e-05), np.float64(0.0001292561654301113), np.float64(0.00017771774664882884), np.float64(0.0002230079504683866), np.float64(0.0002643185721286797), np.float64(0.000300912422607513), np.float64(0.00033213648377616785), np.float64(0.0003574335615233775), np.float64(0.0003763522288974442), np.float64(0.0003885548818308862), np.float64(0.00039382376369301997), np.float64(0.00039206485116219364), np.float64(0.0003833095320741892), np.float64(0.00036771404530554956), np.float64(0.0003455566926871249), np.float64(0.00031723287270130844), np.float64(0.0002832480245867508), np.float64(0.00024420860876317213), np.float64(0.00020081128453080586), np.float64(0.00015383047816867933), np.float64(0.00010410456327932111), np.float64(5.252089999196047e-05), np.float64(-2.5346831164871374e-19)],
        },
        "Q5.xy.y90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(5.2520899991960364e-05), np.float64(0.000104104563279321), np.float64(0.0001538304781686793), np.float64(0.0002008112845308058), np.float64(0.0002442086087631725), np.float64(0.0002832480245867511), np.float64(0.00031723287270130876), np.float64(0.00034555669268712544), np.float64(0.00036771404530555027), np.float64(0.0003833095320741901), np.float64(0.00039206485116219473), np.float64(0.0003938237636930212), np.float64(0.0003885548818308876), np.float64(0.00037635222889744575), np.float64(0.0003574335615233792), np.float64(0.00033213648377616975), np.float64(0.00030091242260751514), np.float64(0.0002643185721286818), np.float64(0.00022300795046838905), np.float64(0.0001777177466488314), np.float64(0.00012925616543011363), np.float64(7.84880048771604e-05), np.float64(2.631922401775875e-05), np.float64(-2.6319224017753773e-05), np.float64(-7.848800487715545e-05), np.float64(-0.0001292561654301089), np.float64(-0.00017771774664882654), np.float64(-0.00022300795046838436), np.float64(-0.0002643185721286776), np.float64(-0.000300912422607511), np.float64(-0.00033213648377616596), np.float64(-0.00035743356152337575), np.float64(-0.0003763522288974426), np.float64(-0.0003885548818308848), np.float64(-0.0003938237636930187), np.float64(-0.00039206485116219256), np.float64(-0.0003833095320741883), np.float64(-0.0003677140453055488), np.float64(-0.00034555669268712425), np.float64(-0.00031723287270130795), np.float64(-0.00028324802458675044), np.float64(-0.00024420860876317186), np.float64(-0.0002008112845308057), np.float64(-0.00015383047816867922), np.float64(-0.00010410456327932107), np.float64(-5.252089999196046e-05), np.float64(2.5346831164871374e-19)],
        },
        "Q5.xy.y90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00017805196945038323), np.float64(0.0007090305361885646), np.float64(0.0015834603751119828), np.float64(0.0027857372650294233), np.float64(0.004294406546357841), np.float64(0.006082545980030891), np.float64(0.008118246175492866), np.float64(0.01036518001452912), np.float64(0.012783250909551198), np.float64(0.01532930832815226), np.float64(0.017957917815380163), np.float64(0.020622171772662404), np.float64(0.023274526525013935), np.float64(0.025867650739043582), np.float64(0.02835527005171975), np.float64(0.03069299283747492), np.float64(0.03283910237781563), np.float64(0.03475530129715221), np.float64(0.03640739498037349), np.float64(0.03776590177656359), np.float64(0.038806579099760846), np.float64(0.03951085603847872)] + [0.03986616475406115] * 2 + [np.float64(0.03951085603847872), np.float64(0.038806579099760846), np.float64(0.03776590177656359), np.float64(0.0364073949803735), np.float64(0.03475530129715221), np.float64(0.032839102377815635), np.float64(0.030692992837474932), np.float64(0.028355270051719752), np.float64(0.02586765073904359), np.float64(0.023274526525013935), np.float64(0.020622171772662404), np.float64(0.017957917815380163), np.float64(0.015329308328152262), np.float64(0.01278325090955121), np.float64(0.010365180014529133), np.float64(0.008118246175492878), np.float64(0.006082545980030899), np.float64(0.0042944065463578355), np.float64(0.0027857372650294276), np.float64(0.0015834603751119852), np.float64(0.0007090305361885669), np.float64(0.00017805196945038543), np.float64(-1.5520457827294054e-35)],
        },
        "Q5.xy.-x90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.00017805196945038323), np.float64(-0.0007090305361885646), np.float64(-0.0015834603751119828), np.float64(-0.0027857372650294233), np.float64(-0.004294406546357841), np.float64(-0.006082545980030891), np.float64(-0.008118246175492866), np.float64(-0.01036518001452912), np.float64(-0.012783250909551198), np.float64(-0.01532930832815226), np.float64(-0.017957917815380163), np.float64(-0.020622171772662404), np.float64(-0.023274526525013935), np.float64(-0.025867650739043582), np.float64(-0.02835527005171975), np.float64(-0.03069299283747492), np.float64(-0.03283910237781563), np.float64(-0.03475530129715221), np.float64(-0.03640739498037349), np.float64(-0.03776590177656359), np.float64(-0.038806579099760846), np.float64(-0.03951085603847872)] + [-0.03986616475406115] * 2 + [np.float64(-0.03951085603847872), np.float64(-0.038806579099760846), np.float64(-0.03776590177656359), np.float64(-0.0364073949803735), np.float64(-0.03475530129715221), np.float64(-0.032839102377815635), np.float64(-0.030692992837474932), np.float64(-0.028355270051719752), np.float64(-0.02586765073904359), np.float64(-0.023274526525013935), np.float64(-0.020622171772662404), np.float64(-0.017957917815380163), np.float64(-0.015329308328152262), np.float64(-0.01278325090955121), np.float64(-0.010365180014529133), np.float64(-0.008118246175492878), np.float64(-0.006082545980030899), np.float64(-0.0042944065463578355), np.float64(-0.0027857372650294276), np.float64(-0.0015834603751119852), np.float64(-0.0007090305361885669), np.float64(-0.00017805196945038543), np.float64(3.104091565458811e-35)],
        },
        "Q5.xy.-x90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(5.252089999196037e-05), np.float64(0.00010410456327932105), np.float64(0.00015383047816867938), np.float64(0.000200811284530806), np.float64(0.0002442086087631728), np.float64(0.00028324802458675147), np.float64(0.00031723287270130925), np.float64(0.00034555669268712604), np.float64(0.0003677140453055511), np.float64(0.0003833095320741911), np.float64(0.00039206485116219587), np.float64(0.0003938237636930225), np.float64(0.00038855488183088907), np.float64(0.0003763522288974473), np.float64(0.00035743356152338095), np.float64(0.0003321364837761716), np.float64(0.00030091242260751715), np.float64(0.000264318572128684), np.float64(0.00022300795046839128), np.float64(0.00017771774664883372), np.float64(0.000129256165430116), np.float64(7.848800487716281e-05), np.float64(2.6319224017761193e-05), np.float64(-2.631922401775133e-05), np.float64(-7.848800487715304e-05), np.float64(-0.00012925616543010655), np.float64(-0.0001777177466488242), np.float64(-0.00022300795046838214), np.float64(-0.0002643185721286754), np.float64(-0.000300912422607509), np.float64(-0.0003321364837761641), np.float64(-0.000357433561523374), np.float64(-0.00037635222889744103), np.float64(-0.0003885548818308833), np.float64(-0.0003938237636930174), np.float64(-0.0003920648511621914), np.float64(-0.0003833095320741873), np.float64(-0.000367714045305548), np.float64(-0.00034555669268712365), np.float64(-0.00031723287270130746), np.float64(-0.00028324802458675006), np.float64(-0.0002442086087631716), np.float64(-0.0002008112845308055), np.float64(-0.00015383047816867914), np.float64(-0.00010410456327932103), np.float64(-5.252089999196045e-05), np.float64(2.5346831164871374e-19)],
        },
        "Q5.xy.-y90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-5.2520899991960337e-05), np.float64(-0.00010410456327932092), np.float64(-0.0001538304781686791), np.float64(-0.00020081128453080548), np.float64(-0.00024420860876317197), np.float64(-0.00028324802458675033), np.float64(-0.0003172328727013078), np.float64(-0.00034555669268712414), np.float64(-0.00036771404530554875), np.float64(-0.0003833095320741883), np.float64(-0.00039206485116219256), np.float64(-0.0003938237636930187), np.float64(-0.0003885548818308848), np.float64(-0.0003763522288974426), np.float64(-0.00035743356152337575), np.float64(-0.00033213648377616596), np.float64(-0.00030091242260751113), np.float64(-0.0002643185721286776), np.float64(-0.0002230079504683846), np.float64(-0.00017771774664882678), np.float64(-0.00012925616543010886), np.float64(-7.848800487715555e-05), np.float64(-2.631922401775387e-05), np.float64(2.631922401775865e-05), np.float64(7.84880048771603e-05), np.float64(0.00012925616543011368), np.float64(0.00017771774664883115), np.float64(0.0002230079504683888), np.float64(0.0002643185721286818), np.float64(0.00030091242260751503), np.float64(0.00033213648377616975), np.float64(0.0003574335615233792), np.float64(0.00037635222889744575), np.float64(0.0003885548818308876), np.float64(0.0003938237636930212), np.float64(0.00039206485116219473), np.float64(0.0003833095320741901), np.float64(0.0003677140453055503), np.float64(0.00034555669268712555), np.float64(0.0003172328727013089), np.float64(0.0002832480245867512), np.float64(0.0002442086087631724), np.float64(0.00020081128453080602), np.float64(0.00015383047816867944), np.float64(0.00010410456327932115), np.float64(5.2520899991960486e-05), np.float64(-2.5346831164871374e-19)],
        },
        "Q5.xy.-y90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.00017805196945038323), np.float64(-0.0007090305361885646), np.float64(-0.0015834603751119828), np.float64(-0.0027857372650294233), np.float64(-0.004294406546357841), np.float64(-0.006082545980030891), np.float64(-0.008118246175492866), np.float64(-0.01036518001452912), np.float64(-0.012783250909551198), np.float64(-0.01532930832815226), np.float64(-0.017957917815380163), np.float64(-0.020622171772662404), np.float64(-0.023274526525013935), np.float64(-0.025867650739043582), np.float64(-0.02835527005171975), np.float64(-0.03069299283747492), np.float64(-0.03283910237781563), np.float64(-0.03475530129715221), np.float64(-0.03640739498037349), np.float64(-0.03776590177656359), np.float64(-0.038806579099760846), np.float64(-0.03951085603847872)] + [-0.03986616475406115] * 2 + [np.float64(-0.03951085603847872), np.float64(-0.038806579099760846), np.float64(-0.03776590177656359), np.float64(-0.0364073949803735), np.float64(-0.03475530129715221), np.float64(-0.032839102377815635), np.float64(-0.030692992837474932), np.float64(-0.028355270051719752), np.float64(-0.02586765073904359), np.float64(-0.023274526525013935), np.float64(-0.020622171772662404), np.float64(-0.017957917815380163), np.float64(-0.015329308328152262), np.float64(-0.01278325090955121), np.float64(-0.010365180014529133), np.float64(-0.008118246175492878), np.float64(-0.006082545980030899), np.float64(-0.0042944065463578355), np.float64(-0.0027857372650294276), np.float64(-0.0015834603751119852), np.float64(-0.0007090305361885669), np.float64(-0.00017805196945038543), np.float64(-1.5520457827294054e-35)],
        },
        "Q5.xy.x180_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00035610393890076646), np.float64(0.0014180610723771292), np.float64(0.0031669207502239656), np.float64(0.0055714745300588465), np.float64(0.008588813092715681), np.float64(0.012165091960061781), np.float64(0.016236492350985732), np.float64(0.02073036002905824), np.float64(0.025566501819102395), np.float64(0.03065861665630452), np.float64(0.035915835630760326), np.float64(0.04124434354532481), np.float64(0.04654905305002787), np.float64(0.051735301478087165), np.float64(0.0567105401034395), np.float64(0.06138598567494984), np.float64(0.06567820475563126), np.float64(0.06951060259430442), np.float64(0.07281478996074699), np.float64(0.07553180355312718), np.float64(0.07761315819952169), np.float64(0.07902171207695743)] + [0.0797323295081223] * 2 + [np.float64(0.07902171207695743), np.float64(0.07761315819952169), np.float64(0.07553180355312718), np.float64(0.072814789960747), np.float64(0.06951060259430442), np.float64(0.06567820475563127), np.float64(0.061385985674949864), np.float64(0.056710540103439504), np.float64(0.05173530147808718), np.float64(0.04654905305002787), np.float64(0.04124434354532481), np.float64(0.035915835630760326), np.float64(0.030658616656304524), np.float64(0.02556650181910242), np.float64(0.020730360029058266), np.float64(0.016236492350985756), np.float64(0.012165091960061799), np.float64(0.008588813092715671), np.float64(0.005571474530058855), np.float64(0.0031669207502239703), np.float64(0.0014180610723771338), np.float64(0.00035610393890077085), np.float64(0.0)],
        },
        "Q5.xy.x180_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.0001050417999839207), np.float64(-0.00020820912655864193), np.float64(-0.0003076609563373584), np.float64(-0.0004016225690616113), np.float64(-0.0004884172175263445), np.float64(-0.0005664960491735014), np.float64(-0.0006344657454026165), np.float64(-0.0006911133853742496), np.float64(-0.000735428090611099), np.float64(-0.0007666190641483784), np.float64(-0.0007841297023243873), np.float64(-0.0007876475273860399), np.float64(-0.0007771097636617724), np.float64(-0.0007527044577948884), np.float64(-0.000714867123046755), np.float64(-0.0006642729675523357), np.float64(-0.0006018248452150263), np.float64(-0.0005286371442573594), np.float64(-0.00044601590093677366), np.float64(-0.0003554354932976582), np.float64(-0.0002585123308602225), np.float64(-0.00015697600975431595), np.float64(-5.263844803551262e-05), np.float64(5.2638448035512424e-05), np.float64(0.00015697600975431576), np.float64(0.0002585123308602226), np.float64(0.0003554354932976577), np.float64(0.0004460159009367732), np.float64(0.0005286371442573594), np.float64(0.000601824845215026), np.float64(0.0006642729675523357), np.float64(0.000714867123046755), np.float64(0.0007527044577948884), np.float64(0.0007771097636617724), np.float64(0.0007876475273860399), np.float64(0.0007841297023243873), np.float64(0.0007666190641483784), np.float64(0.0007354280906110991), np.float64(0.0006911133853742498), np.float64(0.0006344657454026169), np.float64(0.0005664960491735016), np.float64(0.0004884172175263443), np.float64(0.0004016225690616117), np.float64(0.00030766095633735866), np.float64(0.00020820912655864223), np.float64(0.00010504179998392094), np.float64(-5.069366232974275e-19)],
        },
        "Q5.xy.y180_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00010504179998392073), np.float64(0.000208209126558642), np.float64(0.0003076609563373586), np.float64(0.0004016225690616116), np.float64(0.000488417217526345), np.float64(0.0005664960491735022), np.float64(0.0006344657454026175), np.float64(0.0006911133853742509), np.float64(0.0007354280906111005), np.float64(0.0007666190641483803), np.float64(0.0007841297023243895), np.float64(0.0007876475273860424), np.float64(0.0007771097636617752), np.float64(0.0007527044577948915), np.float64(0.0007148671230467584), np.float64(0.0006642729675523395), np.float64(0.0006018248452150303), np.float64(0.0005286371442573636), np.float64(0.0004460159009367781), np.float64(0.0003554354932976628), np.float64(0.00025851233086022726), np.float64(0.0001569760097543208), np.float64(5.26384480355175e-05), np.float64(-5.2638448035507545e-05), np.float64(-0.0001569760097543109), np.float64(-0.0002585123308602178), np.float64(-0.0003554354932976531), np.float64(-0.00044601590093676873), np.float64(-0.0005286371442573552), np.float64(-0.000601824845215022), np.float64(-0.0006642729675523319), np.float64(-0.0007148671230467515), np.float64(-0.0007527044577948852), np.float64(-0.0007771097636617696), np.float64(-0.0007876475273860374), np.float64(-0.0007841297023243851), np.float64(-0.0007666190641483766), np.float64(-0.0007354280906110976), np.float64(-0.0006911133853742485), np.float64(-0.0006344657454026159), np.float64(-0.0005664960491735009), np.float64(-0.0004884172175263437), np.float64(-0.0004016225690616114), np.float64(-0.00030766095633735844), np.float64(-0.00020820912655864215), np.float64(-0.00010504179998392092), np.float64(5.069366232974275e-19)],
        },
        "Q5.xy.y180_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00035610393890076646), np.float64(0.0014180610723771292), np.float64(0.0031669207502239656), np.float64(0.0055714745300588465), np.float64(0.008588813092715681), np.float64(0.012165091960061781), np.float64(0.016236492350985732), np.float64(0.02073036002905824), np.float64(0.025566501819102395), np.float64(0.03065861665630452), np.float64(0.035915835630760326), np.float64(0.04124434354532481), np.float64(0.04654905305002787), np.float64(0.051735301478087165), np.float64(0.0567105401034395), np.float64(0.06138598567494984), np.float64(0.06567820475563126), np.float64(0.06951060259430442), np.float64(0.07281478996074699), np.float64(0.07553180355312718), np.float64(0.07761315819952169), np.float64(0.07902171207695743)] + [0.0797323295081223] * 2 + [np.float64(0.07902171207695743), np.float64(0.07761315819952169), np.float64(0.07553180355312718), np.float64(0.072814789960747), np.float64(0.06951060259430442), np.float64(0.06567820475563127), np.float64(0.061385985674949864), np.float64(0.056710540103439504), np.float64(0.05173530147808718), np.float64(0.04654905305002787), np.float64(0.04124434354532481), np.float64(0.035915835630760326), np.float64(0.030658616656304524), np.float64(0.02556650181910242), np.float64(0.020730360029058266), np.float64(0.016236492350985756), np.float64(0.012165091960061799), np.float64(0.008588813092715671), np.float64(0.005571474530058855), np.float64(0.0031669207502239703), np.float64(0.0014180610723771338), np.float64(0.00035610393890077085), np.float64(-3.104091565458811e-35)],
        },
        "Q5.resonator.const.wf.I": {
            "type": "constant",
            "sample": 0.125,
        },
        "Q5.resonator.const.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "Q5.resonator.readout.wf.I": {
            "type": "constant",
            "sample": 0.004622360156302947,
        },
        "Q5.resonator.readout.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "Q5.z.z0.wf": {
            "type": "constant",
            "sample": 0,
        },
        "Q5.z.z90.wf": {
            "type": "constant",
            "sample": 0.008198709086025924,
        },
        "Q5.z.-z90.wf": {
            "type": "constant",
            "sample": 0.014129931038282084,
        },
        "Q5.z.z180.wf": {
            "type": "constant",
            "sample": 0.011594725583409387,
        },
        "Q5.z.const.wf": {
            "type": "constant",
            "sample": 0.1,
        },
        "Q6.xy.saturation.wf.I": {
            "type": "constant",
            "sample": 0.02,
        },
        "Q6.xy.saturation.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "Q6.xy.x90_Square.wf.I": {
            "type": "constant",
            "sample": 0.05,
        },
        "Q6.xy.x90_Square.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "Q6.xy.y90_Square.wf.I": {
            "type": "constant",
            "sample": -0.05600920201614627,
        },
        "Q6.xy.y90_Square.wf.Q": {
            "type": "constant",
            "sample": 0.11174958295006973,
        },
        "Q6.xy.-x90_Square.wf.I": {
            "type": "constant",
            "sample": -0.125,
        },
        "Q6.xy.-x90_Square.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "Q6.xy.-y90_Square.wf.I": {
            "type": "constant",
            "sample": 0.05600920201614627,
        },
        "Q6.xy.-y90_Square.wf.Q": {
            "type": "constant",
            "sample": -0.11174958295006973,
        },
        "Q6.xy.x180_Square.wf.I": {
            "type": "constant",
            "sample": 0.2,
        },
        "Q6.xy.x180_Square.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "Q6.xy.y180_Square.wf.I": {
            "type": "constant",
            "sample": -0.11201840403229255,
        },
        "Q6.xy.y180_Square.wf.Q": {
            "type": "constant",
            "sample": 0.22349916590013946,
        },
        "Q6.xy.x90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0002110729877424524), np.float64(0.0008405253485031375), np.float64(0.0018771244899922744), np.float64(0.0033023722759725014), np.float64(0.005090835125938254), np.float64(0.007210597877962422), np.float64(0.00962383331551702), np.float64(0.012287477195048286), np.float64(0.01515399672842308), np.float64(0.01817223880665922), np.float64(0.021288342828367106), np.float64(0.024446701843457486), np.float64(0.027590954860483158), np.float64(0.030664992609866548), np.float64(0.03361395881514462), np.float64(0.036385229104521875), np.float64(0.03892935009403177), np.float64(0.041200921884345154), np.float64(0.043159408223049325), np.float64(0.04476985987503274), np.float64(0.04600353829241343), np.float64(0.046838428454606854)] + [0.04725963172688976] * 2 + [np.float64(0.046838428454606854), np.float64(0.04600353829241343), np.float64(0.04476985987503274), np.float64(0.04315940822304933), np.float64(0.04120092188434515), np.float64(0.03892935009403178), np.float64(0.03638522910452189), np.float64(0.033613958815144625), np.float64(0.030664992609866555), np.float64(0.027590954860483158), np.float64(0.024446701843457486), np.float64(0.021288342828367106), np.float64(0.01817223880665922), np.float64(0.015153996728423094), np.float64(0.012287477195048298), np.float64(0.009623833315517034), np.float64(0.007210597877962433), np.float64(0.005090835125938249), np.float64(0.0033023722759725066), np.float64(0.001877124489992277), np.float64(0.0008405253485031401), np.float64(0.00021107298774245502), np.float64(0.0)],
        },
        "Q6.xy.x90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(6.226127862806435e-05), np.float64(0.00012341150326401382), np.float64(0.0001823594467005442), np.float64(0.00023805318149052783), np.float64(0.0002894988516172284), np.float64(0.0003357784078784645), np.float64(0.0003760659904963712), np.float64(0.00040964266660470144), np.float64(0.0004359092596228559), np.float64(0.0004543970415761584), np.float64(0.0004647760975576685), np.float64(0.00046686121306751193), np.float64(0.00046061517917001817), np.float64(0.0004461494564880592), np.float64(0.00042372218618559403), np.float64(0.00039373358343248197), np.float64(0.0003567187955552955), np.float64(0.0003133383523205996), np.float64(0.0002643663787656194), np.float64(0.00021067678091861078), np.float64(0.00015322765092508377), np.float64(9.304416987076856e-05), np.float64(3.1200313400852016e-05), np.float64(-3.1200313400851894e-05), np.float64(-9.304416987076845e-05), np.float64(-0.00015322765092508383), np.float64(-0.0002106767809186105), np.float64(-0.0002643663787656191), np.float64(-0.0003133383523205996), np.float64(-0.0003567187955552954), np.float64(-0.0003937335834324819), np.float64(-0.00042372218618559403), np.float64(-0.0004461494564880592), np.float64(-0.00046061517917001817), np.float64(-0.00046686121306751193), np.float64(-0.0004647760975576685), np.float64(-0.0004543970415761584), np.float64(-0.00043590925962285604), np.float64(-0.0004096426666047016), np.float64(-0.0003760659904963714), np.float64(-0.00033577840787846474), np.float64(-0.00028949885161722835), np.float64(-0.00023805318149052804), np.float64(-0.00018235944670054439), np.float64(-0.000123411503264014), np.float64(-6.226127862806449e-05), np.float64(3.004758329990791e-19)],
        },
        "Q6.xy.y90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-6.226127862806434e-05), np.float64(-0.00012341150326401377), np.float64(-0.0001823594467005441), np.float64(-0.00023805318149052764), np.float64(-0.0002894988516172281), np.float64(-0.0003357784078784641), np.float64(-0.0003760659904963706), np.float64(-0.0004096426666047007), np.float64(-0.00043590925962285496), np.float64(-0.0004543970415761573), np.float64(-0.0004647760975576672), np.float64(-0.0004668612130675104), np.float64(-0.0004606151791700165), np.float64(-0.00044614945648805733), np.float64(-0.000423722186185592), np.float64(-0.00039373358343247974), np.float64(-0.0003567187955552931), np.float64(-0.00031333835232059704), np.float64(-0.0002643663787656167), np.float64(-0.00021067678091860805), np.float64(-0.00015322765092508095), np.float64(-9.304416987076569e-05), np.float64(-3.120031340084912e-05), np.float64(3.120031340085479e-05), np.float64(9.304416987077132e-05), np.float64(0.00015322765092508665), np.float64(0.00021067678091861325), np.float64(0.00026436637876562177), np.float64(0.00031333835232060214), np.float64(0.0003567187955552978), np.float64(0.00039373358343248413), np.float64(0.0004237221861855961), np.float64(0.0004461494564880611), np.float64(0.00046061517917001985), np.float64(0.00046686121306751345), np.float64(0.0004647760975576698), np.float64(0.00045439704157615955), np.float64(0.00043590925962285696), np.float64(0.00040964266660470236), np.float64(0.000376065990496372), np.float64(0.00033577840787846517), np.float64(0.0002894988516172287), np.float64(0.00023805318149052823), np.float64(0.0001823594467005445), np.float64(0.00012341150326401404), np.float64(6.22612786280645e-05), np.float64(-3.004758329990791e-19)],
        },
        "Q6.xy.y90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0002110729877424524), np.float64(0.0008405253485031375), np.float64(0.0018771244899922744), np.float64(0.0033023722759725014), np.float64(0.005090835125938254), np.float64(0.007210597877962422), np.float64(0.00962383331551702), np.float64(0.012287477195048286), np.float64(0.01515399672842308), np.float64(0.01817223880665922), np.float64(0.021288342828367106), np.float64(0.024446701843457486), np.float64(0.027590954860483158), np.float64(0.030664992609866548), np.float64(0.03361395881514462), np.float64(0.036385229104521875), np.float64(0.03892935009403177), np.float64(0.041200921884345154), np.float64(0.043159408223049325), np.float64(0.04476985987503274), np.float64(0.04600353829241343), np.float64(0.046838428454606854)] + [0.04725963172688976] * 2 + [np.float64(0.046838428454606854), np.float64(0.04600353829241343), np.float64(0.04476985987503274), np.float64(0.04315940822304933), np.float64(0.04120092188434515), np.float64(0.03892935009403178), np.float64(0.03638522910452189), np.float64(0.033613958815144625), np.float64(0.030664992609866555), np.float64(0.027590954860483158), np.float64(0.024446701843457486), np.float64(0.021288342828367106), np.float64(0.01817223880665922), np.float64(0.015153996728423094), np.float64(0.012287477195048298), np.float64(0.009623833315517034), np.float64(0.007210597877962433), np.float64(0.005090835125938249), np.float64(0.0033023722759725066), np.float64(0.001877124489992277), np.float64(0.0008405253485031401), np.float64(0.00021107298774245502), np.float64(1.8398838355172846e-35)],
        },
        "Q6.xy.-x90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.0002110729877424524), np.float64(-0.0008405253485031375), np.float64(-0.0018771244899922744), np.float64(-0.0033023722759725014), np.float64(-0.005090835125938254), np.float64(-0.007210597877962422), np.float64(-0.00962383331551702), np.float64(-0.012287477195048286), np.float64(-0.01515399672842308), np.float64(-0.01817223880665922), np.float64(-0.021288342828367106), np.float64(-0.024446701843457486), np.float64(-0.027590954860483158), np.float64(-0.030664992609866548), np.float64(-0.03361395881514462), np.float64(-0.036385229104521875), np.float64(-0.03892935009403177), np.float64(-0.041200921884345154), np.float64(-0.043159408223049325), np.float64(-0.04476985987503274), np.float64(-0.04600353829241343), np.float64(-0.046838428454606854)] + [-0.04725963172688976] * 2 + [np.float64(-0.046838428454606854), np.float64(-0.04600353829241343), np.float64(-0.04476985987503274), np.float64(-0.04315940822304933), np.float64(-0.04120092188434515), np.float64(-0.03892935009403178), np.float64(-0.03638522910452189), np.float64(-0.033613958815144625), np.float64(-0.030664992609866555), np.float64(-0.027590954860483158), np.float64(-0.024446701843457486), np.float64(-0.021288342828367106), np.float64(-0.01817223880665922), np.float64(-0.015153996728423094), np.float64(-0.012287477195048298), np.float64(-0.009623833315517034), np.float64(-0.007210597877962433), np.float64(-0.005090835125938249), np.float64(-0.0033023722759725066), np.float64(-0.001877124489992277), np.float64(-0.0008405253485031401), np.float64(-0.00021107298774245502), np.float64(-3.679767671034569e-35)],
        },
        "Q6.xy.-x90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-6.226127862806433e-05), np.float64(-0.00012341150326401372), np.float64(-0.00018235944670054398), np.float64(-0.00023805318149052742), np.float64(-0.00028949885161722776), np.float64(-0.00033577840787846365), np.float64(-0.00037606599049637), np.float64(-0.0004096426666046999), np.float64(-0.00043590925962285403), np.float64(-0.0004543970415761562), np.float64(-0.0004647760975576659), np.float64(-0.00046686121306750895), np.float64(-0.0004606151791700148), np.float64(-0.0004461494564880555), np.float64(-0.0004237221861855899), np.float64(-0.0003937335834324775), np.float64(-0.0003567187955552907), np.float64(-0.00031333835232059455), np.float64(-0.00026436637876561407), np.float64(-0.0002106767809186053), np.float64(-0.00015322765092507814), np.float64(-9.304416987076283e-05), np.float64(-3.120031340084623e-05), np.float64(3.120031340085768e-05), np.float64(9.304416987077418e-05), np.float64(0.00015322765092508947), np.float64(0.000210676780918616), np.float64(0.0002643663787656244), np.float64(0.00031333835232060463), np.float64(0.0003567187955553002), np.float64(0.00039373358343248636), np.float64(0.00042372218618559815), np.float64(0.00044614945648806297), np.float64(0.00046061517917002153), np.float64(0.0004668612130675149), np.float64(0.0004647760975576711), np.float64(0.00045439704157616064), np.float64(0.0004359092596228579), np.float64(0.0004096426666047031), np.float64(0.0003760659904963726), np.float64(0.0003357784078784656), np.float64(0.000289498851617229), np.float64(0.00023805318149052845), np.float64(0.0001823594467005446), np.float64(0.0001234115032640141), np.float64(6.226127862806451e-05), np.float64(-3.004758329990791e-19)],
        },
        "Q6.xy.-y90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(6.226127862806437e-05), np.float64(0.00012341150326401388), np.float64(0.0001823594467005443), np.float64(0.00023805318149052802), np.float64(0.00028949885161722873), np.float64(0.00033577840787846495), np.float64(0.0003760659904963718), np.float64(0.0004096426666047022), np.float64(0.0004359092596228568), np.float64(0.00045439704157615955), np.float64(0.0004647760975576698), np.float64(0.00046686121306751345), np.float64(0.00046061517917001985), np.float64(0.0004461494564880611), np.float64(0.0004237221861855961), np.float64(0.0003937335834324842), np.float64(0.00035671879555529786), np.float64(0.00031333835232060214), np.float64(0.00026436637876562204), np.float64(0.00021067678091861352), np.float64(0.0001532276509250866), np.float64(9.304416987077143e-05), np.float64(3.120031340085491e-05), np.float64(-3.1200313400849e-05), np.float64(-9.304416987076558e-05), np.float64(-0.000153227650925081), np.float64(-0.00021067678091860777), np.float64(-0.00026436637876561646), np.float64(-0.00031333835232059704), np.float64(-0.00035671879555529304), np.float64(-0.0003937335834324797), np.float64(-0.000423722186185592), np.float64(-0.00044614945648805733), np.float64(-0.0004606151791700165), np.float64(-0.0004668612130675104), np.float64(-0.0004647760975576672), np.float64(-0.0004543970415761573), np.float64(-0.0004359092596228551), np.float64(-0.00040964266660470085), np.float64(-0.0003760659904963708), np.float64(-0.0003357784078784643), np.float64(-0.00028949885161722803), np.float64(-0.00023805318149052785), np.float64(-0.00018235944670054428), np.float64(-0.00012341150326401393), np.float64(-6.226127862806447e-05), np.float64(3.004758329990791e-19)],
        },
        "Q6.xy.-y90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.0002110729877424524), np.float64(-0.0008405253485031375), np.float64(-0.0018771244899922744), np.float64(-0.0033023722759725014), np.float64(-0.005090835125938254), np.float64(-0.007210597877962422), np.float64(-0.00962383331551702), np.float64(-0.012287477195048286), np.float64(-0.01515399672842308), np.float64(-0.01817223880665922), np.float64(-0.021288342828367106), np.float64(-0.024446701843457486), np.float64(-0.027590954860483158), np.float64(-0.030664992609866548), np.float64(-0.03361395881514462), np.float64(-0.036385229104521875), np.float64(-0.03892935009403177), np.float64(-0.041200921884345154), np.float64(-0.043159408223049325), np.float64(-0.04476985987503274), np.float64(-0.04600353829241343), np.float64(-0.046838428454606854)] + [-0.04725963172688976] * 2 + [np.float64(-0.046838428454606854), np.float64(-0.04600353829241343), np.float64(-0.04476985987503274), np.float64(-0.04315940822304933), np.float64(-0.04120092188434515), np.float64(-0.03892935009403178), np.float64(-0.03638522910452189), np.float64(-0.033613958815144625), np.float64(-0.030664992609866555), np.float64(-0.027590954860483158), np.float64(-0.024446701843457486), np.float64(-0.021288342828367106), np.float64(-0.01817223880665922), np.float64(-0.015153996728423094), np.float64(-0.012287477195048298), np.float64(-0.009623833315517034), np.float64(-0.007210597877962433), np.float64(-0.005090835125938249), np.float64(-0.0033023722759725066), np.float64(-0.001877124489992277), np.float64(-0.0008405253485031401), np.float64(-0.00021107298774245502), np.float64(1.8398838355172846e-35)],
        },
        "Q6.xy.x180_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0004221459754849048), np.float64(0.001681050697006275), np.float64(0.0037542489799845488), np.float64(0.006604744551945003), np.float64(0.010181670251876508), np.float64(0.014421195755924845), np.float64(0.01924766663103404), np.float64(0.024574954390096573), np.float64(0.03030799345684616), np.float64(0.03634447761331844), np.float64(0.04257668565673421), np.float64(0.04889340368691497), np.float64(0.055181909720966316), np.float64(0.061329985219733096), np.float64(0.06722791763028924), np.float64(0.07277045820904375), np.float64(0.07785870018806354), np.float64(0.08240184376869031), np.float64(0.08631881644609865), np.float64(0.08953971975006549), np.float64(0.09200707658482686), np.float64(0.09367685690921371)] + [0.09451926345377952] * 2 + [np.float64(0.09367685690921371), np.float64(0.09200707658482686), np.float64(0.08953971975006549), np.float64(0.08631881644609866), np.float64(0.0824018437686903), np.float64(0.07785870018806355), np.float64(0.07277045820904378), np.float64(0.06722791763028925), np.float64(0.06132998521973311), np.float64(0.055181909720966316), np.float64(0.04889340368691497), np.float64(0.04257668565673421), np.float64(0.03634447761331844), np.float64(0.030307993456846188), np.float64(0.024574954390096597), np.float64(0.01924766663103407), np.float64(0.014421195755924866), np.float64(0.010181670251876497), np.float64(0.006604744551945013), np.float64(0.003754248979984554), np.float64(0.0016810506970062803), np.float64(0.00042214597548491004), np.float64(0.0)],
        },
        "Q6.xy.x180_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0001245225572561287), np.float64(0.00024682300652802765), np.float64(0.0003647188934010884), np.float64(0.00047610636298105565), np.float64(0.0005789977032344568), np.float64(0.000671556815756929), np.float64(0.0007521319809927424), np.float64(0.0008192853332094029), np.float64(0.0008718185192457118), np.float64(0.0009087940831523168), np.float64(0.000929552195115337), np.float64(0.0009337224261350239), np.float64(0.0009212303583400363), np.float64(0.0008922989129761185), np.float64(0.0008474443723711881), np.float64(0.0007874671668649639), np.float64(0.000713437591110591), np.float64(0.0006266767046411992), np.float64(0.0005287327575312388), np.float64(0.00042135356183722157), np.float64(0.00030645530185016755), np.float64(0.00018608833974153712), np.float64(6.240062680170403e-05), np.float64(-6.240062680170379e-05), np.float64(-0.0001860883397415369), np.float64(-0.00030645530185016766), np.float64(-0.000421353561837221), np.float64(-0.0005287327575312382), np.float64(-0.0006266767046411992), np.float64(-0.0007134375911105908), np.float64(-0.0007874671668649638), np.float64(-0.0008474443723711881), np.float64(-0.0008922989129761185), np.float64(-0.0009212303583400363), np.float64(-0.0009337224261350239), np.float64(-0.000929552195115337), np.float64(-0.0009087940831523168), np.float64(-0.0008718185192457121), np.float64(-0.0008192853332094032), np.float64(-0.0007521319809927428), np.float64(-0.0006715568157569295), np.float64(-0.0005789977032344567), np.float64(-0.0004761063629810561), np.float64(-0.00036471889340108877), np.float64(-0.000246823006528028), np.float64(-0.00012452255725612898), np.float64(6.009516659981582e-19)],
        },
        "Q6.xy.y180_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.00012452255725612868), np.float64(-0.00024682300652802754), np.float64(-0.0003647188934010882), np.float64(-0.00047610636298105527), np.float64(-0.0005789977032344562), np.float64(-0.0006715568157569282), np.float64(-0.0007521319809927412), np.float64(-0.0008192853332094014), np.float64(-0.0008718185192457099), np.float64(-0.0009087940831523146), np.float64(-0.0009295521951153344), np.float64(-0.0009337224261350208), np.float64(-0.000921230358340033), np.float64(-0.0008922989129761147), np.float64(-0.000847444372371184), np.float64(-0.0007874671668649595), np.float64(-0.0007134375911105862), np.float64(-0.0006266767046411941), np.float64(-0.0005287327575312335), np.float64(-0.0004213535618372161), np.float64(-0.0003064553018501619), np.float64(-0.00018608833974153137), np.float64(-6.240062680169824e-05), np.float64(6.240062680170957e-05), np.float64(0.00018608833974154265), np.float64(0.0003064553018501733), np.float64(0.0004213535618372265), np.float64(0.0005287327575312435), np.float64(0.0006266767046412043), np.float64(0.0007134375911105956), np.float64(0.0007874671668649683), np.float64(0.0008474443723711922), np.float64(0.0008922989129761222), np.float64(0.0009212303583400397), np.float64(0.0009337224261350269), np.float64(0.0009295521951153396), np.float64(0.0009087940831523191), np.float64(0.0008718185192457139), np.float64(0.0008192853332094047), np.float64(0.000752131980992744), np.float64(0.0006715568157569303), np.float64(0.0005789977032344574), np.float64(0.00047610636298105647), np.float64(0.000364718893401089), np.float64(0.0002468230065280281), np.float64(0.000124522557256129), np.float64(-6.009516659981582e-19)],
        },
        "Q6.xy.y180_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0004221459754849048), np.float64(0.001681050697006275), np.float64(0.0037542489799845488), np.float64(0.006604744551945003), np.float64(0.010181670251876508), np.float64(0.014421195755924845), np.float64(0.01924766663103404), np.float64(0.024574954390096573), np.float64(0.03030799345684616), np.float64(0.03634447761331844), np.float64(0.04257668565673421), np.float64(0.04889340368691497), np.float64(0.055181909720966316), np.float64(0.061329985219733096), np.float64(0.06722791763028924), np.float64(0.07277045820904375), np.float64(0.07785870018806354), np.float64(0.08240184376869031), np.float64(0.08631881644609865), np.float64(0.08953971975006549), np.float64(0.09200707658482686), np.float64(0.09367685690921371)] + [0.09451926345377952] * 2 + [np.float64(0.09367685690921371), np.float64(0.09200707658482686), np.float64(0.08953971975006549), np.float64(0.08631881644609866), np.float64(0.0824018437686903), np.float64(0.07785870018806355), np.float64(0.07277045820904378), np.float64(0.06722791763028925), np.float64(0.06132998521973311), np.float64(0.055181909720966316), np.float64(0.04889340368691497), np.float64(0.04257668565673421), np.float64(0.03634447761331844), np.float64(0.030307993456846188), np.float64(0.024574954390096597), np.float64(0.01924766663103407), np.float64(0.014421195755924866), np.float64(0.010181670251876497), np.float64(0.006604744551945013), np.float64(0.003754248979984554), np.float64(0.0016810506970062803), np.float64(0.00042214597548491004), np.float64(3.679767671034569e-35)],
        },
        "Q6.xy.ef_probe.wf.I": {
            "type": "constant",
            "sample": 0.016058381070845503,
        },
        "Q6.xy.ef_probe.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "Q6.xy.EF_x180.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0004221459754849048), np.float64(0.001681050697006275), np.float64(0.0037542489799845488), np.float64(0.006604744551945003), np.float64(0.010181670251876508), np.float64(0.014421195755924845), np.float64(0.01924766663103404), np.float64(0.024574954390096573), np.float64(0.03030799345684616), np.float64(0.03634447761331844), np.float64(0.04257668565673421), np.float64(0.04889340368691497), np.float64(0.055181909720966316), np.float64(0.061329985219733096), np.float64(0.06722791763028924), np.float64(0.07277045820904375), np.float64(0.07785870018806354), np.float64(0.08240184376869031), np.float64(0.08631881644609865), np.float64(0.08953971975006549), np.float64(0.09200707658482686), np.float64(0.09367685690921371)] + [0.09451926345377952] * 2 + [np.float64(0.09367685690921371), np.float64(0.09200707658482686), np.float64(0.08953971975006549), np.float64(0.08631881644609866), np.float64(0.0824018437686903), np.float64(0.07785870018806355), np.float64(0.07277045820904378), np.float64(0.06722791763028925), np.float64(0.06132998521973311), np.float64(0.055181909720966316), np.float64(0.04889340368691497), np.float64(0.04257668565673421), np.float64(0.03634447761331844), np.float64(0.030307993456846188), np.float64(0.024574954390096597), np.float64(0.01924766663103407), np.float64(0.014421195755924866), np.float64(0.010181670251876497), np.float64(0.006604744551945013), np.float64(0.003754248979984554), np.float64(0.0016810506970062803), np.float64(0.00042214597548491004), np.float64(0.0)],
        },
        "Q6.xy.EF_x180.wf.Q": {
            "type": "arbitrary",
            "samples": [0.0] * 48,
        },
        "Q6.resonator.const.wf.I": {
            "type": "constant",
            "sample": 0.1,
        },
        "Q6.resonator.const.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "Q6.resonator.readout.wf.I": {
            "type": "constant",
            "sample": 0.009254668249120386,
        },
        "Q6.resonator.readout.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "Q6.resonator.readout_hi.wf.I": {
            "type": "constant",
            "sample": 0.04164600712104174,
        },
        "Q6.resonator.readout_hi.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "Q6.z.z0.wf": {
            "type": "constant",
            "sample": 0,
        },
        "Q6.z.z90.wf": {
            "type": "constant",
            "sample": 0.018092837171983473,
        },
        "Q6.z.-z90.wf": {
            "type": "constant",
            "sample": 0.03133771323494617,
        },
        "Q6.z.z180.wf": {
            "type": "constant",
            "sample": 0.0255871357104271,
        },
        "Q6.z.const.wf": {
            "type": "constant",
            "sample": 0.1,
        },
    },
    "digital_waveforms": {
        "ON": {
            "samples": [[1, 0]],
        },
    },
    "integration_weights": {
        "Q1.resonator.readout.iw1": {
            "cosine": [(np.float64(0.533336737108043), 1500)],
            "sine": [(np.float64(-0.8459030233135157), 1500)],
        },
        "Q1.resonator.readout.iw2": {
            "cosine": [(np.float64(0.8459030233135157), 1500)],
            "sine": [(np.float64(0.533336737108043), 1500)],
        },
        "Q1.resonator.readout.iw3": {
            "cosine": [(np.float64(-0.8459030233135157), 1500)],
            "sine": [(np.float64(-0.533336737108043), 1500)],
        },
        "Q1.resonator.readout_GEF.iw1": {
            "cosine": [(np.float64(0.4210429279695824), 3000)],
            "sine": [(np.float64(-0.9070407117692133), 3000)],
        },
        "Q1.resonator.readout_GEF.iw2": {
            "cosine": [(np.float64(0.9070407117692133), 3000)],
            "sine": [(np.float64(0.4210429279695824), 3000)],
        },
        "Q1.resonator.readout_GEF.iw3": {
            "cosine": [(np.float64(-0.9070407117692133), 3000)],
            "sine": [(np.float64(-0.4210429279695824), 3000)],
        },
        "Q2.resonator.readout.iw1": {
            "cosine": [(np.float64(0.17025390956481526), 2000)],
            "sine": [(np.float64(-0.9854002264450195), 2000)],
        },
        "Q2.resonator.readout.iw2": {
            "cosine": [(np.float64(0.9854002264450195), 2000)],
            "sine": [(np.float64(0.17025390956481526), 2000)],
        },
        "Q2.resonator.readout.iw3": {
            "cosine": [(np.float64(-0.9854002264450195), 2000)],
            "sine": [(np.float64(-0.17025390956481526), 2000)],
        },
        "Q2.resonator.readout_GEF.iw1": {
            "cosine": [(np.float64(0.07558332898677288), 2000)],
            "sine": [(np.float64(-0.9971394889278417), 2000)],
        },
        "Q2.resonator.readout_GEF.iw2": {
            "cosine": [(np.float64(0.9971394889278417), 2000)],
            "sine": [(np.float64(0.07558332898677288), 2000)],
        },
        "Q2.resonator.readout_GEF.iw3": {
            "cosine": [(np.float64(-0.9971394889278417), 2000)],
            "sine": [(np.float64(-0.07558332898677288), 2000)],
        },
        "Q3.resonator.readout.iw1": {
            "cosine": [(np.float64(-0.3699762803669606), 1700)],
            "sine": [(np.float64(0.9290412003597194), 1700)],
        },
        "Q3.resonator.readout.iw2": {
            "cosine": [(np.float64(-0.9290412003597194), 1700)],
            "sine": [(np.float64(-0.3699762803669606), 1700)],
        },
        "Q3.resonator.readout.iw3": {
            "cosine": [(np.float64(0.9290412003597194), 1700)],
            "sine": [(np.float64(0.3699762803669606), 1700)],
        },
        "Q3.resonator.readout_GEF.iw1": {
            "cosine": [(np.float64(-0.2659884256682973), 3000)],
            "sine": [(np.float64(0.9639762224300455), 3000)],
        },
        "Q3.resonator.readout_GEF.iw2": {
            "cosine": [(np.float64(-0.9639762224300455), 3000)],
            "sine": [(np.float64(-0.2659884256682973), 3000)],
        },
        "Q3.resonator.readout_GEF.iw3": {
            "cosine": [(np.float64(0.9639762224300455), 3000)],
            "sine": [(np.float64(0.2659884256682973), 3000)],
        },
        "Q4.resonator.readout.iw1": {
            "cosine": [(np.float64(-0.9981656754717049), 2000)],
            "sine": [(np.float64(-0.06054159157236587), 2000)],
        },
        "Q4.resonator.readout.iw2": {
            "cosine": [(np.float64(0.06054159157236587), 2000)],
            "sine": [(np.float64(-0.9981656754717049), 2000)],
        },
        "Q4.resonator.readout.iw3": {
            "cosine": [(np.float64(-0.06054159157236587), 2000)],
            "sine": [(np.float64(0.9981656754717049), 2000)],
        },
        "Q4.resonator.readout_GEF.iw1": {
            "cosine": [(np.float64(-0.999919664336511), 3000)],
            "sine": [(np.float64(0.01267536481365321), 3000)],
        },
        "Q4.resonator.readout_GEF.iw2": {
            "cosine": [(np.float64(-0.01267536481365321), 3000)],
            "sine": [(np.float64(-0.999919664336511), 3000)],
        },
        "Q4.resonator.readout_GEF.iw3": {
            "cosine": [(np.float64(0.01267536481365321), 3000)],
            "sine": [(np.float64(0.999919664336511), 3000)],
        },
        "Q5.resonator.readout.iw1": {
            "cosine": [(np.float64(0.8424076066127445), 2000)],
            "sine": [(np.float64(-0.5388408153814885), 2000)],
        },
        "Q5.resonator.readout.iw2": {
            "cosine": [(np.float64(0.5388408153814885), 2000)],
            "sine": [(np.float64(0.8424076066127445), 2000)],
        },
        "Q5.resonator.readout.iw3": {
            "cosine": [(np.float64(-0.5388408153814885), 2000)],
            "sine": [(np.float64(-0.8424076066127445), 2000)],
        },
        "Q6.resonator.readout.iw1": {
            "cosine": [(np.float64(0.16707072113746588), 2000)],
            "sine": [(np.float64(0.9859449143530318), 2000)],
        },
        "Q6.resonator.readout.iw2": {
            "cosine": [(np.float64(-0.9859449143530318), 2000)],
            "sine": [(np.float64(0.16707072113746588), 2000)],
        },
        "Q6.resonator.readout.iw3": {
            "cosine": [(np.float64(0.9859449143530318), 2000)],
            "sine": [(np.float64(-0.16707072113746588), 2000)],
        },
        "Q6.resonator.readout_hi.iw1": {
            "cosine": [(np.float64(0.16707072113746588), 2000)],
            "sine": [(np.float64(0.9859449143530318), 2000)],
        },
        "Q6.resonator.readout_hi.iw2": {
            "cosine": [(np.float64(-0.9859449143530318), 2000)],
            "sine": [(np.float64(0.16707072113746588), 2000)],
        },
        "Q6.resonator.readout_hi.iw3": {
            "cosine": [(np.float64(0.9859449143530318), 2000)],
            "sine": [(np.float64(-0.16707072113746588), 2000)],
        },
    },
    "mixers": {},
    "oscillators": {},
}

loaded_config = None

