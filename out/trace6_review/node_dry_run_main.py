
# Single QUA script generated at 2026-12-09 01:08:18.587115
# QUA library version: 1.4.1


from qm import CompilerOptionArguments
from qm.qua import *

with program() as prog:
    r1 = declare_output_stream("client", stream_id='r1')
    r2 = declare_output_stream("client", stream_id='r2')
    r3 = declare_output_stream("client", stream_id='r3')
    v1 = declare(int, )
    v2 = declare(int, )
    v3 = declare(int, )
    v4 = declare(int, )
    v5 = declare(int, )
    v6 = declare(int, )
    v7 = declare(int, )
    v8 = declare(int, )
    v9 = declare(int, )
    v10 = declare(int, )
    v11 = declare(fixed, )
    v12 = declare(fixed, )
    v13 = declare(fixed, )
    v14 = declare(fixed, )
    v15 = declare(fixed, )
    v16 = declare(fixed, )
    a1 = declare(fixed, value=[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.2222222222222222, 0.23539999999999997, 0.24933333333333335, 0.2641111111111111, 0.27975555555555554, 0.29633333333333334, 0.3138888888888889, 0.3324888888888889, 0.3522, 0.37306666666666666, 0.3951777777777778, 0.41857777777777777, 0.4434, 0.4696666666666667, 0.4974888888888889, 1.5133333333333332, 1.5133333333333332, 1.5133333333333332, 1.5133333333333332, 1.5133333333333332, 1.5133333333333332, 1.5133333333333332, 1.5133333333333332, 1.5133333333333332, 1.5133333333333332, 1.5133333333333332, 1.5133333333333332, 1.5133333333333332, 1.5133333333333332, 1.5133333333333332, 1.5133333333333332, 1.5133333333333332, 1.5133333333333332, 1.5133333333333332, 1.5133333333333332, 1.5133333333333332, 1.5133333333333332, 1.5133333333333332, 1.5133333333333332, 1.5133333333333332, 1.5133333333333332, 1.5133333333333332, 1.5133333333333332, 1.5133333333333332, 1.5133333333333332, 1.5133333333333332, 1.5133333333333332, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0])
    a2 = declare(int, value=[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0])
    a3 = declare(int, value=[4, 4, 500, 2500, 6250, 12500, 20000, 30000, 45000, 65000, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 750, 750, 750, 750, 750, 750, 750, 750, 750, 750, 750, 750, 750, 750, 750, 750, 750, 2500, 2500, 7500, 7500, 15000, 15000, 25000, 25000, 40000, 40000, 62500, 62500, 75000, 75000, 100000, 100000, 175000, 175000, 40000, 40000, 40000, 40000, 40000, 40000, 62500, 62500, 62500, 62500, 62500, 62500, 4, 4, 500, 2500, 6250, 12500, 20000, 30000, 45000, 65000])
    a4 = declare(int, value=[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0])
    a5 = declare(int, value=[4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 15000, 15000, 30000, 30000, 4, 4, 15000, 15000, 30000, 30000, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4])
    a6 = declare(int, value=[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0])
    a7 = declare(int, value=[0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1])
    a8 = declare(int, value=[300, 300, 250, 250, 250, 250, 250, 250, 250, 250, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 200, 200, 200, 200, 200, 200, 200, 200, 200, 200, 200, 200, 200, 200, 200, 150, 150, 150, 150, 150, 150, 150, 150, 150, 150, 150, 150, 150, 150, 150, 150, 150, 150, 150, 150, 400, 400, 400, 400, 400, 400, 400, 400, 400, 400, 400, 400, 150, 150, 250, 250, 250, 250, 250, 250, 250, 250])
    a9 = declare(int, value=[125000, 125000, 125000, 125000, 125000, 125000, 125000, 125000, 125000, 125000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 250000, 250000, 250000, 250000, 250000, 250000, 250000, 250000, 250000, 250000, 250000, 250000, 250000, 250000, 250000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 125000, 125000, 125000, 125000, 125000, 125000, 125000, 125000])
    a10 = declare(int, value=[253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 251095000, 251195000, 251295000, 251395000, 251495000, 251595000, 251695000, 251795000, 251895000, 251995000, 252095000, 252195000, 252295000, 252395000, 252495000, 252595000, 252695000, 252795000, 252895000, 252995000, 253095000, 253195000, 253295000, 253395000, 253495000, 253595000, 253695000, 253795000, 253895000, 253995000, 254095000, 254195000, 254295000, 254395000, 254495000, 254595000, 254695000, 254795000, 254895000, 254995000, 255095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000, 253095000])
    a11 = declare(fixed, value=[1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0])
    set_dc_offset('Q1.z', 'single', 0.7790484619705509)
    set_dc_offset('Q2.z', 'single', -0.7900981583212392)
    set_dc_offset('Q3.z', 'single', 0.16481305785313052)
    set_dc_offset('Q4.z', 'single', 0.5615468918228065)
    set_dc_offset('Q5.z', 'single', -0.15721846010595497)
    set_dc_offset('Q6.z', 'single', 0.16492749114432398)
    wait(64, 'Q6.z')
    align('Q6.z', 'Q6.xy', 'Q6.resonator')
    align()
    with for_each_((v12,v2,v3,v4,v5,v6,v7,v8,v9,v10,v11),(a1,a2,a3,a4,a5,a6,a7,a8,a9,a10,a11)):
        with for_(v1,0,(v1<v8),(v1+1)):
            save(v1, r1)
            wait(v9, 'Q6.xy', 'Q6.resonator')
            align('Q6.z', 'Q6.xy', 'Q6.resonator')
            with if_((v7==1)):
                play('x180', 'Q6.xy')
            align('Q6.z', 'Q6.xy', 'Q6.resonator')
            with if_((v2==1)):
                measure('readout_hi', 'Q6.resonator', dual_demod.full("iw1", "iw2", v13), dual_demod.full("iw3", "iw1", v14), amplitude_scale=v12)
            wait(v3, 'Q6.resonator')
            align('Q6.z', 'Q6.xy', 'Q6.resonator')
            with if_((v4==1)):
                play('x180', 'Q6.xy')
            align('Q6.z', 'Q6.xy', 'Q6.resonator')
            wait(v5, 'Q6.resonator')
            align('Q6.z', 'Q6.xy', 'Q6.resonator')
            with if_((v6==1)):
                play('x180', 'Q6.xy')
            align('Q6.z', 'Q6.xy', 'Q6.resonator')
            update_frequency('Q6.resonator', v10, 'Hz', False)
            measure('readout', 'Q6.resonator', dual_demod.full("iw1", "iw2", v15), dual_demod.full("iw3", "iw1", v16), amplitude_scale=v11)
            update_frequency('Q6.resonator', 253095000, 'Hz', False)
            save(v15, r2)
            save(v16, r3)
            wait(750, 'Q6.resonator')
            align('Q6.z', 'Q6.xy', 'Q6.resonator')
    with stream_processing():
        r1.save("n")
        r2.buffer(18160).save("I")
        r3.buffer(18160).save("Q")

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
                            "upconverter_frequency": 5200000000,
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
            "intermediate_frequency": 72151816.06434822,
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
            "intermediate_frequency": -94059633.98169899,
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
            "intermediate_frequency": -139003002.751482,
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
            "intermediate_frequency": -153716271.36853695,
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
                "EF_x180": "Q5.xy.EF_x180.pulse",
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
            "intermediate_frequency": -103475886.260746,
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
                "readout_GEF": "Q5.resonator.readout_GEF.pulse",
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
                "EF_x180": "Q6.xy.EF_x180.pulse",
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
            },
            "intermediate_frequency": -104163707.15812778,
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
                "readout_GEF": "Q6.resonator.readout_GEF.pulse",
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
        "Q5.xy.EF_x180.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "I": "Q5.xy.EF_x180.wf.I",
                "Q": "Q5.xy.EF_x180.wf.Q",
            },
            "digital_marker": "ON",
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
        "Q5.resonator.readout_GEF.pulse": {
            "operation": "measurement",
            "length": 3000,
            "waveforms": {
                "I": "Q5.resonator.readout_GEF.wf.I",
                "Q": "Q5.resonator.readout_GEF.wf.Q",
            },
            "digital_marker": "ON",
            "integration_weights": {
                "iw1": "Q5.resonator.readout_GEF.iw1",
                "iw2": "Q5.resonator.readout_GEF.iw2",
                "iw3": "Q5.resonator.readout_GEF.iw3",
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
        "Q6.xy.EF_x180.pulse": {
            "operation": "control",
            "length": 48,
            "waveforms": {
                "I": "Q6.xy.EF_x180.wf.I",
                "Q": "Q6.xy.EF_x180.wf.Q",
            },
            "digital_marker": "ON",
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
        "Q6.resonator.readout_GEF.pulse": {
            "operation": "measurement",
            "length": 3000,
            "waveforms": {
                "I": "Q6.resonator.readout_GEF.wf.I",
                "Q": "Q6.resonator.readout_GEF.wf.Q",
            },
            "digital_marker": "ON",
            "integration_weights": {
                "iw1": "Q6.resonator.readout_GEF.iw1",
                "iw2": "Q6.resonator.readout_GEF.iw2",
                "iw3": "Q6.resonator.readout_GEF.iw3",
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
            "samples": [np.float64(0.0), np.float64(0.0003656793376632675), np.float64(0.0014561917942093716), np.float64(0.0032520771490165213), np.float64(0.005721287785382872), np.float64(0.00881976058100578), np.float64(0.01249220321544317), np.float64(0.016673080862881724), np.float64(0.021287785662656083), np.float64(0.026253968098289872), np.float64(0.03148300652656816), np.float64(0.03688158863286011), np.float64(0.04235337659158417), np.float64(0.04780072621698782), np.float64(0.05312642942595562), np.float64(0.05823544891855531), np.float64(0.06303661412090653), np.float64(0.06744424812623159), np.float64(0.0713796966012867), np.float64(0.07477273137480196), np.float64(0.07756280366086155), np.float64(0.07970012455342265), np.float64(0.08114655351052347)] + [0.081876278973158] * 2 + [np.float64(0.08114655351052347), np.float64(0.07970012455342265), np.float64(0.07756280366086155), np.float64(0.07477273137480198), np.float64(0.0713796966012867), np.float64(0.0674442481262316), np.float64(0.06303661412090654), np.float64(0.05823544891855532), np.float64(0.05312642942595563), np.float64(0.04780072621698782), np.float64(0.04235337659158417), np.float64(0.03688158863286011), np.float64(0.031483006526568165), np.float64(0.026253968098289896), np.float64(0.021287785662656107), np.float64(0.01667308086288175), np.float64(0.01249220321544319), np.float64(0.00881976058100577), np.float64(0.005721287785382881), np.float64(0.003252077149016526), np.float64(0.0014561917942093761), np.float64(0.00036567933766327207), np.float64(0.0)],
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
            "samples": [np.float64(0.0), np.float64(0.00021026446151168948), np.float64(0.0008373056717498281), np.float64(0.001869934065462831), np.float64(0.0032897223645014704), np.float64(0.005071334413033992), np.float64(0.00718297730184716), np.float64(0.009586968713564355), np.float64(0.012240409364491871), np.float64(0.015095948543352729), np.float64(0.018102629085851172), np.float64(0.021206796706476745), np.float64(0.02435305746050028), np.float64(0.02748526625022993), np.float64(0.03054752873560955), np.float64(0.03348519877004121), np.float64(0.03624585356216579), np.float64(0.038780229161816684), np.float64(0.04104309957637766), np.float64(0.04299408382969246), np.float64(0.04459836656154105), np.float64(0.04582731930856739), np.float64(0.04665901137988637)] + [0.047078601210782174] * 2 + [np.float64(0.04665901137988637), np.float64(0.04582731930856739), np.float64(0.04459836656154105), np.float64(0.04299408382969248), np.float64(0.041043099576377653), np.float64(0.03878022916181669), np.float64(0.036245853562165795), np.float64(0.03348519877004122), np.float64(0.030547528735609553), np.float64(0.02748526625022993), np.float64(0.02435305746050028), np.float64(0.021206796706476745), np.float64(0.018102629085851175), np.float64(0.015095948543352743), np.float64(0.012240409364491884), np.float64(0.009586968713564367), np.float64(0.007182977301847171), np.float64(0.005071334413033987), np.float64(0.0032897223645014756), np.float64(0.0018699340654628337), np.float64(0.0008373056717498308), np.float64(0.00021026446151169208), np.float64(0.0)],
        },
        "Q1.xy.x90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.00038456978824829424), np.float64(-0.0007622769195146702), np.float64(-0.0011263812010936314), np.float64(-0.0014703851834546107), np.float64(-0.001788150107382771), np.float64(-0.0020740054502826235), np.float64(-0.00232285011678808), np.float64(-0.002530243467930114), np.float64(-0.002692484564444354), np.float64(-0.0028066782101199405), np.float64(-0.002870786616644496), np.float64(-0.002883665767984833), np.float64(-0.00284508583538017), np.float64(-0.002755735278641813), np.float64(-0.0026172085605715126), np.float64(-0.0024319776937349914), np.float64(-0.0022033481273391487), np.float64(-0.0019353997614126519), np.float64(-0.0016329141408932758), np.float64(-0.0013012891288452044), np.float64(-0.0009464425814647775), np.float64(-0.0005747067437964727), np.float64(-0.00019271525067006325), np.float64(0.00019271525067006255), np.float64(0.000574706743796472), np.float64(0.0009464425814647779), np.float64(0.001301289128845203), np.float64(0.0016329141408932743), np.float64(0.0019353997614126523), np.float64(0.002203348127339148), np.float64(0.0024319776937349914), np.float64(0.002617208560571512), np.float64(0.002755735278641813), np.float64(0.00284508583538017), np.float64(0.002883665767984833), np.float64(0.002870786616644496), np.float64(0.0028066782101199405), np.float64(0.0026924845644443547), np.float64(0.002530243467930115), np.float64(0.0023228501167880814), np.float64(0.0020740054502826244), np.float64(0.0017881501073827703), np.float64(0.001470385183454612), np.float64(0.0011263812010936325), np.float64(0.0007622769195146713), np.float64(0.00038456978824829506), np.float64(-1.855951724995567e-18)],
        },
        "Q1.xy.y90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00038456978824829424), np.float64(0.0007622769195146702), np.float64(0.0011263812010936316), np.float64(0.001470385183454611), np.float64(0.0017881501073827711), np.float64(0.002074005450282624), np.float64(0.0023228501167880805), np.float64(0.002530243467930115), np.float64(0.0026924845644443547), np.float64(0.002806678210119942), np.float64(0.0028707866166444974), np.float64(0.0028836657679848342), np.float64(0.0028450858353801715), np.float64(0.0027557352786418145), np.float64(0.0026172085605715148), np.float64(0.0024319776937349936), np.float64(0.002203348127339151), np.float64(0.0019353997614126545), np.float64(0.0016329141408932784), np.float64(0.0013012891288452073), np.float64(0.0009464425814647803), np.float64(0.0005747067437964755), np.float64(0.00019271525067006613), np.float64(-0.00019271525067005967), np.float64(-0.0005747067437964692), np.float64(-0.0009464425814647751), np.float64(-0.0013012891288452), np.float64(-0.0016329141408932717), np.float64(-0.0019353997614126497), np.float64(-0.0022033481273391457), np.float64(-0.0024319776937349893), np.float64(-0.00261720856057151), np.float64(-0.002755735278641811), np.float64(-0.002845085835380168), np.float64(-0.0028836657679848316), np.float64(-0.0028707866166444948), np.float64(-0.002806678210119939), np.float64(-0.002692484564444354), np.float64(-0.002530243467930114), np.float64(-0.002322850116788081), np.float64(-0.002074005450282624), np.float64(-0.00178815010738277), np.float64(-0.0014703851834546118), np.float64(-0.0011263812010936323), np.float64(-0.0007622769195146713), np.float64(-0.00038456978824829506), np.float64(1.855951724995567e-18)],
        },
        "Q1.xy.y90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00021026446151168945), np.float64(0.0008373056717498281), np.float64(0.001869934065462831), np.float64(0.0032897223645014704), np.float64(0.005071334413033992), np.float64(0.00718297730184716), np.float64(0.009586968713564355), np.float64(0.012240409364491871), np.float64(0.015095948543352729), np.float64(0.018102629085851172), np.float64(0.021206796706476745), np.float64(0.02435305746050028), np.float64(0.02748526625022993), np.float64(0.03054752873560955), np.float64(0.03348519877004121), np.float64(0.03624585356216579), np.float64(0.038780229161816684), np.float64(0.04104309957637766), np.float64(0.04299408382969246), np.float64(0.04459836656154105), np.float64(0.04582731930856739), np.float64(0.04665901137988637)] + [0.047078601210782174] * 2 + [np.float64(0.04665901137988637), np.float64(0.04582731930856739), np.float64(0.04459836656154105), np.float64(0.04299408382969248), np.float64(0.041043099576377653), np.float64(0.03878022916181669), np.float64(0.036245853562165795), np.float64(0.03348519877004122), np.float64(0.030547528735609553), np.float64(0.02748526625022993), np.float64(0.02435305746050028), np.float64(0.021206796706476745), np.float64(0.018102629085851175), np.float64(0.015095948543352743), np.float64(0.012240409364491884), np.float64(0.009586968713564367), np.float64(0.007182977301847171), np.float64(0.005071334413033987), np.float64(0.0032897223645014756), np.float64(0.0018699340654628337), np.float64(0.0008373056717498308), np.float64(0.0002102644615116921), np.float64(-1.1364426696939149e-34)],
        },
        "Q1.xy.-x90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.00021026446151168942), np.float64(-0.000837305671749828), np.float64(-0.0018699340654628309), np.float64(-0.0032897223645014704), np.float64(-0.005071334413033992), np.float64(-0.00718297730184716), np.float64(-0.009586968713564355), np.float64(-0.012240409364491871), np.float64(-0.015095948543352729), np.float64(-0.018102629085851172), np.float64(-0.021206796706476745), np.float64(-0.02435305746050028), np.float64(-0.02748526625022993), np.float64(-0.03054752873560955), np.float64(-0.03348519877004121), np.float64(-0.03624585356216579), np.float64(-0.038780229161816684), np.float64(-0.04104309957637766), np.float64(-0.04299408382969246), np.float64(-0.04459836656154105), np.float64(-0.04582731930856739), np.float64(-0.04665901137988637)] + [-0.047078601210782174] * 2 + [np.float64(-0.04665901137988637), np.float64(-0.04582731930856739), np.float64(-0.04459836656154105), np.float64(-0.04299408382969248), np.float64(-0.041043099576377653), np.float64(-0.03878022916181669), np.float64(-0.036245853562165795), np.float64(-0.03348519877004122), np.float64(-0.030547528735609553), np.float64(-0.02748526625022993), np.float64(-0.02435305746050028), np.float64(-0.021206796706476745), np.float64(-0.018102629085851175), np.float64(-0.015095948543352743), np.float64(-0.012240409364491884), np.float64(-0.009586968713564367), np.float64(-0.007182977301847171), np.float64(-0.005071334413033987), np.float64(-0.0032897223645014756), np.float64(-0.001869934065462834), np.float64(-0.0008373056717498309), np.float64(-0.00021026446151169214), np.float64(2.2728853393878297e-34)],
        },
        "Q1.xy.-x90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00038456978824829424), np.float64(0.0007622769195146703), np.float64(0.0011263812010936316), np.float64(0.0014703851834546111), np.float64(0.0017881501073827716), np.float64(0.0020740054502826244), np.float64(0.0023228501167880814), np.float64(0.0025302434679301154), np.float64(0.0026924845644443556), np.float64(0.0028066782101199427), np.float64(0.0028707866166444987), np.float64(0.002883665767984836), np.float64(0.0028450858353801733), np.float64(0.0027557352786418167), np.float64(0.0026172085605715165), np.float64(0.0024319776937349958), np.float64(0.0022033481273391535), np.float64(0.0019353997614126569), np.float64(0.001632914140893281), np.float64(0.0013012891288452099), np.float64(0.0009464425814647831), np.float64(0.0005747067437964784), np.float64(0.00019271525067006903), np.float64(-0.00019271525067005677), np.float64(-0.0005747067437964663), np.float64(-0.0009464425814647723), np.float64(-0.0013012891288451975), np.float64(-0.0016329141408932691), np.float64(-0.0019353997614126473), np.float64(-0.002203348127339143), np.float64(-0.002431977693734987), np.float64(-0.0026172085605715083), np.float64(-0.002755735278641809), np.float64(-0.0028450858353801663), np.float64(-0.00288366576798483), np.float64(-0.0028707866166444935), np.float64(-0.0028066782101199383), np.float64(-0.002692484564444353), np.float64(-0.0025302434679301137), np.float64(-0.00232285011678808), np.float64(-0.0020740054502826235), np.float64(-0.0017881501073827696), np.float64(-0.0014703851834546116), np.float64(-0.0011263812010936323), np.float64(-0.0007622769195146712), np.float64(-0.00038456978824829506), np.float64(1.855951724995567e-18)],
        },
        "Q1.xy.-y90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.00038456978824829424), np.float64(-0.0007622769195146702), np.float64(-0.0011263812010936312), np.float64(-0.0014703851834546105), np.float64(-0.0017881501073827707), np.float64(-0.002074005450282623), np.float64(-0.0023228501167880796), np.float64(-0.0025302434679301132), np.float64(-0.002692484564444353), np.float64(-0.002806678210119939), np.float64(-0.0028707866166444948), np.float64(-0.0028836657679848316), np.float64(-0.002845085835380168), np.float64(-0.002755735278641811), np.float64(-0.0026172085605715104), np.float64(-0.0024319776937349893), np.float64(-0.0022033481273391465), np.float64(-0.0019353997614126493), np.float64(-0.0016329141408932732), np.float64(-0.0013012891288452016), np.float64(-0.0009464425814647747), np.float64(-0.0005747067437964699), np.float64(-0.00019271525067006038), np.float64(0.00019271525067006542), np.float64(0.0005747067437964748), np.float64(0.0009464425814647808), np.float64(0.0013012891288452057), np.float64(0.001632914140893277), np.float64(0.001935399761412655), np.float64(0.00220334812733915), np.float64(0.0024319776937349936), np.float64(0.0026172085605715143), np.float64(0.0027557352786418145), np.float64(0.0028450858353801715), np.float64(0.0028836657679848342), np.float64(0.0028707866166444974), np.float64(0.002806678210119942), np.float64(0.0026924845644443556), np.float64(0.002530243467930116), np.float64(0.002322850116788082), np.float64(0.002074005450282625), np.float64(0.0017881501073827705), np.float64(0.0014703851834546122), np.float64(0.0011263812010936327), np.float64(0.0007622769195146713), np.float64(0.00038456978824829506), np.float64(-1.855951724995567e-18)],
        },
        "Q1.xy.-y90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.0002102644615116895), np.float64(-0.0008373056717498281), np.float64(-0.001869934065462831), np.float64(-0.0032897223645014704), np.float64(-0.005071334413033992), np.float64(-0.00718297730184716), np.float64(-0.009586968713564355), np.float64(-0.012240409364491871), np.float64(-0.015095948543352729), np.float64(-0.018102629085851172), np.float64(-0.021206796706476745), np.float64(-0.02435305746050028), np.float64(-0.02748526625022993), np.float64(-0.03054752873560955), np.float64(-0.03348519877004121), np.float64(-0.03624585356216579), np.float64(-0.038780229161816684), np.float64(-0.04104309957637766), np.float64(-0.04299408382969246), np.float64(-0.04459836656154105), np.float64(-0.04582731930856739), np.float64(-0.04665901137988637)] + [-0.047078601210782174] * 2 + [np.float64(-0.04665901137988637), np.float64(-0.04582731930856739), np.float64(-0.04459836656154105), np.float64(-0.04299408382969248), np.float64(-0.041043099576377653), np.float64(-0.03878022916181669), np.float64(-0.036245853562165795), np.float64(-0.03348519877004122), np.float64(-0.030547528735609553), np.float64(-0.02748526625022993), np.float64(-0.02435305746050028), np.float64(-0.021206796706476745), np.float64(-0.018102629085851175), np.float64(-0.015095948543352743), np.float64(-0.012240409364491884), np.float64(-0.009586968713564367), np.float64(-0.007182977301847171), np.float64(-0.005071334413033987), np.float64(-0.0032897223645014756), np.float64(-0.0018699340654628337), np.float64(-0.0008373056717498308), np.float64(-0.00021026446151169205), np.float64(-1.1364426696939149e-34)],
        },
        "Q1.xy.x180_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00042052892302337896), np.float64(0.0016746113434996561), np.float64(0.003739868130925662), np.float64(0.006579444729002941), np.float64(0.010142668826067984), np.float64(0.01436595460369432), np.float64(0.01917393742712871), np.float64(0.024480818728983743), np.float64(0.030191897086705458), np.float64(0.036205258171702344), np.float64(0.04241359341295349), np.float64(0.04870611492100056), np.float64(0.05497053250045986), np.float64(0.0610950574712191), np.float64(0.06697039754008242), np.float64(0.07249170712433158), np.float64(0.07756045832363337), np.float64(0.08208619915275532), np.float64(0.08598816765938493), np.float64(0.0891967331230821), np.float64(0.09165463861713478), np.float64(0.09331802275977275)] + [0.09415720242156435] * 2 + [np.float64(0.09331802275977275), np.float64(0.09165463861713478), np.float64(0.0891967331230821), np.float64(0.08598816765938495), np.float64(0.08208619915275531), np.float64(0.07756045832363338), np.float64(0.07249170712433159), np.float64(0.06697039754008244), np.float64(0.06109505747121911), np.float64(0.05497053250045986), np.float64(0.04870611492100056), np.float64(0.04241359341295349), np.float64(0.03620525817170235), np.float64(0.030191897086705485), np.float64(0.024480818728983767), np.float64(0.019173937427128734), np.float64(0.014365954603694341), np.float64(0.010142668826067973), np.float64(0.006579444729002951), np.float64(0.0037398681309256674), np.float64(0.0016746113434996616), np.float64(0.00042052892302338416), np.float64(0.0)],
        },
        "Q1.xy.x180_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.0007691395764965885), np.float64(-0.0015245538390293405), np.float64(-0.002252762402187263), np.float64(-0.0029407703669092214), np.float64(-0.003576300214765542), np.float64(-0.004148010900565247), np.float64(-0.00464570023357616), np.float64(-0.005060486935860228), np.float64(-0.005384969128888708), np.float64(-0.005613356420239881), np.float64(-0.005741573233288992), np.float64(-0.005767331535969666), np.float64(-0.00569017167076034), np.float64(-0.005511470557283626), np.float64(-0.005234417121143025), np.float64(-0.004863955387469983), np.float64(-0.004406696254678297), np.float64(-0.0038707995228253037), np.float64(-0.0032658282817865517), np.float64(-0.002602578257690409), np.float64(-0.001892885162929555), np.float64(-0.0011494134875929454), np.float64(-0.0003854305013401265), np.float64(0.0003854305013401251), np.float64(0.001149413487592944), np.float64(0.0018928851629295559), np.float64(0.002602578257690406), np.float64(0.0032658282817865487), np.float64(0.0038707995228253046), np.float64(0.004406696254678296), np.float64(0.004863955387469983), np.float64(0.005234417121143024), np.float64(0.005511470557283626), np.float64(0.00569017167076034), np.float64(0.005767331535969666), np.float64(0.005741573233288992), np.float64(0.005613356420239881), np.float64(0.0053849691288887095), np.float64(0.00506048693586023), np.float64(0.004645700233576163), np.float64(0.004148010900565249), np.float64(0.0035763002147655406), np.float64(0.002940770366909224), np.float64(0.002252762402187265), np.float64(0.0015245538390293426), np.float64(0.0007691395764965901), np.float64(-3.711903449991134e-18)],
        },
        "Q1.xy.y180_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0007691395764965885), np.float64(0.0015245538390293405), np.float64(0.0022527624021872633), np.float64(0.002940770366909222), np.float64(0.0035763002147655423), np.float64(0.004148010900565248), np.float64(0.004645700233576161), np.float64(0.00506048693586023), np.float64(0.0053849691288887095), np.float64(0.005613356420239884), np.float64(0.005741573233288995), np.float64(0.0057673315359696685), np.float64(0.005690171670760343), np.float64(0.005511470557283629), np.float64(0.0052344171211430295), np.float64(0.004863955387469987), np.float64(0.004406696254678302), np.float64(0.003870799522825309), np.float64(0.003265828281786557), np.float64(0.0026025782576904145), np.float64(0.0018928851629295607), np.float64(0.001149413487592951), np.float64(0.00038543050134013225), np.float64(-0.00038543050134011935), np.float64(-0.0011494134875929384), np.float64(-0.0018928851629295502), np.float64(-0.0026025782576904), np.float64(-0.0032658282817865435), np.float64(-0.0038707995228252994), np.float64(-0.004406696254678291), np.float64(-0.0048639553874699785), np.float64(-0.00523441712114302), np.float64(-0.005511470557283622), np.float64(-0.005690171670760336), np.float64(-0.005767331535969663), np.float64(-0.0057415732332889895), np.float64(-0.005613356420239878), np.float64(-0.005384969128888708), np.float64(-0.005060486935860228), np.float64(-0.004645700233576162), np.float64(-0.004148010900565248), np.float64(-0.00357630021476554), np.float64(-0.0029407703669092236), np.float64(-0.0022527624021872646), np.float64(-0.0015245538390293426), np.float64(-0.0007691395764965901), np.float64(3.711903449991134e-18)],
        },
        "Q1.xy.y180_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0004205289230233789), np.float64(0.0016746113434996561), np.float64(0.003739868130925662), np.float64(0.006579444729002941), np.float64(0.010142668826067984), np.float64(0.01436595460369432), np.float64(0.01917393742712871), np.float64(0.024480818728983743), np.float64(0.030191897086705458), np.float64(0.036205258171702344), np.float64(0.04241359341295349), np.float64(0.04870611492100056), np.float64(0.05497053250045986), np.float64(0.0610950574712191), np.float64(0.06697039754008242), np.float64(0.07249170712433158), np.float64(0.07756045832363337), np.float64(0.08208619915275532), np.float64(0.08598816765938493), np.float64(0.0891967331230821), np.float64(0.09165463861713478), np.float64(0.09331802275977275)] + [0.09415720242156435] * 2 + [np.float64(0.09331802275977275), np.float64(0.09165463861713478), np.float64(0.0891967331230821), np.float64(0.08598816765938495), np.float64(0.08208619915275531), np.float64(0.07756045832363338), np.float64(0.07249170712433159), np.float64(0.06697039754008244), np.float64(0.06109505747121911), np.float64(0.05497053250045986), np.float64(0.04870611492100056), np.float64(0.04241359341295349), np.float64(0.03620525817170235), np.float64(0.030191897086705485), np.float64(0.024480818728983767), np.float64(0.019173937427128734), np.float64(0.014365954603694341), np.float64(0.010142668826067973), np.float64(0.006579444729002951), np.float64(0.0037398681309256674), np.float64(0.0016746113434996616), np.float64(0.0004205289230233842), np.float64(-2.2728853393878297e-34)],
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
            "samples": [np.float64(0.0), np.float64(0.00017765599689175922), np.float64(0.0007074537120937581), np.float64(0.0015799388928270733), np.float64(0.0027795420203719622), np.float64(0.004284856148498261), np.float64(0.006069018910928001), np.float64(0.008100191880898023), np.float64(0.010342128728639835), np.float64(0.01275482203799301), np.float64(0.015295217239694372), np.float64(0.017917980921186488), np.float64(0.020576309802438707), np.float64(0.023222765941588095), np.float64(0.025810123266135823), np.float64(0.028292210323329705), np.float64(0.030624734210832383), np.float64(0.03276607098461286), np.float64(0.03467800843921381), np.float64(0.03632642800546323), np.float64(0.037681913597149626), np.float64(0.0387202765417773), np.float64(0.039422987228000105)] + [0.039777505766974856] * 2 + [np.float64(0.039422987228000105), np.float64(0.0387202765417773), np.float64(0.037681913597149626), np.float64(0.036326428005463235), np.float64(0.03467800843921381), np.float64(0.032766070984612865), np.float64(0.030624734210832394), np.float64(0.02829221032332971), np.float64(0.025810123266135826), np.float64(0.023222765941588095), np.float64(0.020576309802438707), np.float64(0.017917980921186488), np.float64(0.015295217239694374), np.float64(0.012754822037993021), np.float64(0.010342128728639847), np.float64(0.008100191880898035), np.float64(0.00606901891092801), np.float64(0.004284856148498256), np.float64(0.0027795420203719666), np.float64(0.0015799388928270754), np.float64(0.0007074537120937603), np.float64(0.00017765599689176145), np.float64(0.0)],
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
            "samples": [np.float64(0.0), np.float64(0.00020423959975411515), np.float64(0.0008133137385203262), np.float64(0.0018163534738631127), np.float64(0.0031954595379428317), np.float64(0.004926021750374351), np.float64(0.006977158187479051), np.float64(0.009312266270944471), np.float64(0.01188967594170144), np.float64(0.014663393263115325), np.float64(0.017583921183874907), np.float64(0.020599142814045655), np.float64(0.02365525145220524), np.float64(0.026697710767305143), np.float64(0.0296722280007902), np.float64(0.03252572282216126), np.float64(0.035207274548730405), np.float64(0.03766903082640988), np.float64(0.03986706155610439), np.float64(0.041762142827370216), np.float64(0.043320456870026336), np.float64(0.04451419553306439), np.float64(0.045322056521762265)] + [0.045729623537638084] * 2 + [np.float64(0.045322056521762265), np.float64(0.04451419553306439), np.float64(0.043320456870026336), np.float64(0.04176214282737022), np.float64(0.03986706155610439), np.float64(0.037669030826409884), np.float64(0.03520727454873042), np.float64(0.03252572282216126), np.float64(0.029672228000790203), np.float64(0.026697710767305143), np.float64(0.02365525145220524), np.float64(0.020599142814045655), np.float64(0.01758392118387491), np.float64(0.014663393263115339), np.float64(0.011889675941701454), np.float64(0.009312266270944483), np.float64(0.006977158187479061), np.float64(0.004926021750374346), np.float64(0.003195459537942837), np.float64(0.0018163534738631153), np.float64(0.0008133137385203287), np.float64(0.00020423959975411767), np.float64(0.0)],
        },
        "Q2.xy.x90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-9.036839884048402e-05), np.float64(-0.00017912417146279252), np.float64(-0.0002646834690018171), np.float64(-0.0003455194837660364), np.float64(-0.0004201896951569423), np.float64(-0.0004873616114832939), np.float64(-0.0005458365483069151), np.float64(-0.0005945710189948917), np.float64(-0.0006326953557632553), np.float64(-0.0006595292289191926), np.float64(-0.0006745937873605292), np.float64(-0.0006776202036849938), np.float64(-0.000668554471421579), np.float64(-0.0006475583687772966), np.float64(-0.0006150065717012409), np.float64(-0.0005714799677834004), np.float64(-0.0005177552903018533), np.float64(-0.00045479125739901895), np.float64(-0.0003837114637336944), np.float64(-0.0003057843299077487), np.float64(-0.00022240046747043363), np.float64(-0.00013504786342234432), np.float64(-4.5285327052139756e-05), np.float64(4.5285327052139586e-05), np.float64(0.00013504786342234418), np.float64(0.00022240046747043374), np.float64(0.0003057843299077483), np.float64(0.0003837114637336941), np.float64(0.000454791257399019), np.float64(0.000517755290301853), np.float64(0.0005714799677834002), np.float64(0.0006150065717012408), np.float64(0.0006475583687772966), np.float64(0.000668554471421579), np.float64(0.0006776202036849938), np.float64(0.0006745937873605292), np.float64(0.0006595292289191926), np.float64(0.0006326953557632555), np.float64(0.0005945710189948918), np.float64(0.0005458365483069153), np.float64(0.00048736161148329413), np.float64(0.0004201896951569421), np.float64(0.0003455194837660367), np.float64(0.00026468346900181735), np.float64(0.00017912417146279276), np.float64(9.036839884048423e-05), np.float64(-4.361221053714108e-19)],
        },
        "Q2.xy.y90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(9.036839884048404e-05), np.float64(0.00017912417146279257), np.float64(0.0002646834690018172), np.float64(0.00034551948376603664), np.float64(0.0004201896951569426), np.float64(0.00048736161148329435), np.float64(0.0005458365483069157), np.float64(0.0005945710189948925), np.float64(0.0006326953557632562), np.float64(0.0006595292289191937), np.float64(0.0006745937873605305), np.float64(0.0006776202036849952), np.float64(0.0006685544714215806), np.float64(0.0006475583687772984), np.float64(0.0006150065717012429), np.float64(0.0005714799677834025), np.float64(0.0005177552903018555), np.float64(0.0004547912573990214), np.float64(0.00038371146373369696), np.float64(0.00030578432990775137), np.float64(0.00022240046747043637), np.float64(0.00013504786342234708), np.float64(4.5285327052142554e-05), np.float64(-4.528532705213679e-05), np.float64(-0.00013504786342234142), np.float64(-0.000222400467470431), np.float64(-0.0003057843299077456), np.float64(-0.00038371146373369154), np.float64(-0.00045479125739901656), np.float64(-0.0005177552903018508), np.float64(-0.0005714799677833981), np.float64(-0.0006150065717012388), np.float64(-0.0006475583687772947), np.float64(-0.0006685544714215774), np.float64(-0.0006776202036849924), np.float64(-0.0006745937873605279), np.float64(-0.0006595292289191915), np.float64(-0.0006326953557632546), np.float64(-0.0005945710189948911), np.float64(-0.0005458365483069148), np.float64(-0.0004873616114832937), np.float64(-0.0004201896951569418), np.float64(-0.0003455194837660365), np.float64(-0.00026468346900181724), np.float64(-0.0001791241714627927), np.float64(-9.036839884048421e-05), np.float64(4.361221053714108e-19)],
        },
        "Q2.xy.y90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00020423959975411515), np.float64(0.0008133137385203262), np.float64(0.0018163534738631127), np.float64(0.0031954595379428317), np.float64(0.004926021750374351), np.float64(0.006977158187479051), np.float64(0.009312266270944471), np.float64(0.01188967594170144), np.float64(0.014663393263115325), np.float64(0.017583921183874907), np.float64(0.020599142814045655), np.float64(0.02365525145220524), np.float64(0.026697710767305143), np.float64(0.0296722280007902), np.float64(0.03252572282216126), np.float64(0.035207274548730405), np.float64(0.03766903082640988), np.float64(0.03986706155610439), np.float64(0.041762142827370216), np.float64(0.043320456870026336), np.float64(0.04451419553306439), np.float64(0.045322056521762265)] + [0.045729623537638084] * 2 + [np.float64(0.045322056521762265), np.float64(0.04451419553306439), np.float64(0.043320456870026336), np.float64(0.04176214282737022), np.float64(0.03986706155610439), np.float64(0.037669030826409884), np.float64(0.03520727454873042), np.float64(0.03252572282216126), np.float64(0.029672228000790203), np.float64(0.026697710767305143), np.float64(0.02365525145220524), np.float64(0.020599142814045655), np.float64(0.01758392118387491), np.float64(0.014663393263115339), np.float64(0.011889675941701454), np.float64(0.009312266270944483), np.float64(0.006977158187479061), np.float64(0.004926021750374346), np.float64(0.003195459537942837), np.float64(0.0018163534738631153), np.float64(0.0008133137385203287), np.float64(0.00020423959975411767), np.float64(-2.670477701902515e-35)],
        },
        "Q2.xy.-x90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.00020423959975411515), np.float64(-0.0008133137385203262), np.float64(-0.0018163534738631127), np.float64(-0.0031954595379428317), np.float64(-0.004926021750374351), np.float64(-0.006977158187479051), np.float64(-0.009312266270944471), np.float64(-0.01188967594170144), np.float64(-0.014663393263115325), np.float64(-0.017583921183874907), np.float64(-0.020599142814045655), np.float64(-0.02365525145220524), np.float64(-0.026697710767305143), np.float64(-0.0296722280007902), np.float64(-0.03252572282216126), np.float64(-0.035207274548730405), np.float64(-0.03766903082640988), np.float64(-0.03986706155610439), np.float64(-0.041762142827370216), np.float64(-0.043320456870026336), np.float64(-0.04451419553306439), np.float64(-0.045322056521762265)] + [-0.045729623537638084] * 2 + [np.float64(-0.045322056521762265), np.float64(-0.04451419553306439), np.float64(-0.043320456870026336), np.float64(-0.04176214282737022), np.float64(-0.03986706155610439), np.float64(-0.037669030826409884), np.float64(-0.03520727454873042), np.float64(-0.03252572282216126), np.float64(-0.029672228000790203), np.float64(-0.026697710767305143), np.float64(-0.02365525145220524), np.float64(-0.020599142814045655), np.float64(-0.01758392118387491), np.float64(-0.014663393263115339), np.float64(-0.011889675941701454), np.float64(-0.009312266270944483), np.float64(-0.006977158187479061), np.float64(-0.004926021750374346), np.float64(-0.003195459537942837), np.float64(-0.0018163534738631153), np.float64(-0.0008133137385203287), np.float64(-0.00020423959975411767), np.float64(5.34095540380503e-35)],
        },
        "Q2.xy.-x90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(9.036839884048405e-05), np.float64(0.00017912417146279263), np.float64(0.0002646834690018173), np.float64(0.0003455194837660368), np.float64(0.00042018969515694287), np.float64(0.0004873616114832948), np.float64(0.0005458365483069163), np.float64(0.0005945710189948931), np.float64(0.0006326953557632571), np.float64(0.0006595292289191948), np.float64(0.0006745937873605317), np.float64(0.0006776202036849967), np.float64(0.0006685544714215822), np.float64(0.0006475583687773003), np.float64(0.0006150065717012449), np.float64(0.0005714799677834047), np.float64(0.0005177552903018579), np.float64(0.0004547912573990238), np.float64(0.0003837114637336995), np.float64(0.000305784329907754), np.float64(0.00022240046747043908), np.float64(0.00013504786342234988), np.float64(4.528532705214535e-05), np.float64(-4.528532705213399e-05), np.float64(-0.00013504786342233863), np.float64(-0.0002224004674704283), np.float64(-0.00030578432990774297), np.float64(-0.000383711463733689), np.float64(-0.0004547912573990141), np.float64(-0.0005177552903018484), np.float64(-0.0005714799677833959), np.float64(-0.0006150065717012368), np.float64(-0.0006475583687772929), np.float64(-0.0006685544714215757), np.float64(-0.0006776202036849908), np.float64(-0.0006745937873605267), np.float64(-0.0006595292289191904), np.float64(-0.0006326953557632537), np.float64(-0.0005945710189948904), np.float64(-0.0005458365483069142), np.float64(-0.00048736161148329327), np.float64(-0.0004201896951569415), np.float64(-0.0003455194837660363), np.float64(-0.00026468346900181713), np.float64(-0.00017912417146279266), np.float64(-9.03683988404842e-05), np.float64(4.361221053714108e-19)],
        },
        "Q2.xy.-y90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-9.036839884048401e-05), np.float64(-0.00017912417146279247), np.float64(-0.00026468346900181697), np.float64(-0.0003455194837660362), np.float64(-0.00042018969515694195), np.float64(-0.0004873616114832935), np.float64(-0.0005458365483069146), np.float64(-0.000594571018994891), np.float64(-0.0006326953557632544), np.float64(-0.0006595292289191915), np.float64(-0.0006745937873605279), np.float64(-0.0006776202036849924), np.float64(-0.0006685544714215774), np.float64(-0.0006475583687772947), np.float64(-0.000615006571701239), np.float64(-0.0005714799677833982), np.float64(-0.000517755290301851), np.float64(-0.0004547912573990165), np.float64(-0.00038371146373369187), np.float64(-0.00030578432990774606), np.float64(-0.0002224004674704309), np.float64(-0.00013504786342234155), np.float64(-4.528532705213696e-05), np.float64(4.5285327052142385e-05), np.float64(0.00013504786342234695), np.float64(0.00022240046747043648), np.float64(0.00030578432990775094), np.float64(0.00038371146373369664), np.float64(0.00045479125739902144), np.float64(0.0005177552903018553), np.float64(0.0005714799677834024), np.float64(0.0006150065717012427), np.float64(0.0006475583687772984), np.float64(0.0006685544714215806), np.float64(0.0006776202036849952), np.float64(0.0006745937873605305), np.float64(0.0006595292289191937), np.float64(0.0006326953557632564), np.float64(0.0005945710189948926), np.float64(0.0005458365483069159), np.float64(0.00048736161148329457), np.float64(0.00042018969515694244), np.float64(0.0003455194837660369), np.float64(0.00026468346900181746), np.float64(0.00017912417146279282), np.float64(9.036839884048424e-05), np.float64(-4.361221053714108e-19)],
        },
        "Q2.xy.-y90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.00020423959975411515), np.float64(-0.0008133137385203262), np.float64(-0.0018163534738631127), np.float64(-0.0031954595379428317), np.float64(-0.004926021750374351), np.float64(-0.006977158187479051), np.float64(-0.009312266270944471), np.float64(-0.01188967594170144), np.float64(-0.014663393263115325), np.float64(-0.017583921183874907), np.float64(-0.020599142814045655), np.float64(-0.02365525145220524), np.float64(-0.026697710767305143), np.float64(-0.0296722280007902), np.float64(-0.03252572282216126), np.float64(-0.035207274548730405), np.float64(-0.03766903082640988), np.float64(-0.03986706155610439), np.float64(-0.041762142827370216), np.float64(-0.043320456870026336), np.float64(-0.04451419553306439), np.float64(-0.045322056521762265)] + [-0.045729623537638084] * 2 + [np.float64(-0.045322056521762265), np.float64(-0.04451419553306439), np.float64(-0.043320456870026336), np.float64(-0.04176214282737022), np.float64(-0.03986706155610439), np.float64(-0.037669030826409884), np.float64(-0.03520727454873042), np.float64(-0.03252572282216126), np.float64(-0.029672228000790203), np.float64(-0.026697710767305143), np.float64(-0.02365525145220524), np.float64(-0.020599142814045655), np.float64(-0.01758392118387491), np.float64(-0.014663393263115339), np.float64(-0.011889675941701454), np.float64(-0.009312266270944483), np.float64(-0.006977158187479061), np.float64(-0.004926021750374346), np.float64(-0.003195459537942837), np.float64(-0.0018163534738631153), np.float64(-0.0008133137385203287), np.float64(-0.00020423959975411767), np.float64(-2.670477701902515e-35)],
        },
        "Q2.xy.x180_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0004084791995082303), np.float64(0.0016266274770406525), np.float64(0.0036327069477262255), np.float64(0.006390919075885663), np.float64(0.009852043500748702), np.float64(0.013954316374958102), np.float64(0.018624532541888943), np.float64(0.02377935188340288), np.float64(0.02932678652623065), np.float64(0.035167842367749814), np.float64(0.04119828562809131), np.float64(0.04731050290441048), np.float64(0.053395421534610285), np.float64(0.0593444560015804), np.float64(0.06505144564432253), np.float64(0.07041454909746081), np.float64(0.07533806165281975), np.float64(0.07973412311220877), np.float64(0.08352428565474043), np.float64(0.08664091374005267), np.float64(0.08902839106612878), np.float64(0.09064411304352453)] + [0.09145924707527617] * 2 + [np.float64(0.09064411304352453), np.float64(0.08902839106612878), np.float64(0.08664091374005267), np.float64(0.08352428565474045), np.float64(0.07973412311220877), np.float64(0.07533806165281977), np.float64(0.07041454909746084), np.float64(0.06505144564432253), np.float64(0.059344456001580406), np.float64(0.053395421534610285), np.float64(0.04731050290441048), np.float64(0.04119828562809131), np.float64(0.03516784236774982), np.float64(0.029326786526230678), np.float64(0.023779351883402907), np.float64(0.018624532541888967), np.float64(0.013954316374958121), np.float64(0.009852043500748692), np.float64(0.006390919075885674), np.float64(0.0036327069477262307), np.float64(0.0016266274770406575), np.float64(0.00040847919950823535), np.float64(0.0)],
        },
        "Q2.xy.x180_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.00018073679768096804), np.float64(-0.00035824834292558504), np.float64(-0.0005293669380036342), np.float64(-0.0006910389675320728), np.float64(-0.0008403793903138846), np.float64(-0.0009747232229665878), np.float64(-0.0010916730966138303), np.float64(-0.0011891420379897834), np.float64(-0.0012653907115265106), np.float64(-0.0013190584578383852), np.float64(-0.0013491875747210585), np.float64(-0.0013552404073699875), np.float64(-0.001337108942843158), np.float64(-0.0012951167375545932), np.float64(-0.0012300131434024818), np.float64(-0.0011429599355668007), np.float64(-0.0010355105806037065), np.float64(-0.0009095825147980379), np.float64(-0.0007674229274673888), np.float64(-0.0006115686598154974), np.float64(-0.00044480093494086726), np.float64(-0.00027009572684468864), np.float64(-9.057065410427951e-05), np.float64(9.057065410427917e-05), np.float64(0.00027009572684468837), np.float64(0.0004448009349408675), np.float64(0.0006115686598154966), np.float64(0.0007674229274673882), np.float64(0.000909582514798038), np.float64(0.001035510580603706), np.float64(0.0011429599355668005), np.float64(0.0012300131434024816), np.float64(0.0012951167375545932), np.float64(0.001337108942843158), np.float64(0.0013552404073699875), np.float64(0.0013491875747210585), np.float64(0.0013190584578383852), np.float64(0.001265390711526511), np.float64(0.0011891420379897836), np.float64(0.0010916730966138307), np.float64(0.0009747232229665883), np.float64(0.0008403793903138842), np.float64(0.0006910389675320734), np.float64(0.0005293669380036347), np.float64(0.00035824834292558553), np.float64(0.00018073679768096845), np.float64(-8.722442107428216e-19)],
        },
        "Q2.xy.y180_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00018073679768096807), np.float64(0.00035824834292558515), np.float64(0.0005293669380036344), np.float64(0.0006910389675320733), np.float64(0.0008403793903138852), np.float64(0.0009747232229665887), np.float64(0.0010916730966138313), np.float64(0.001189142037989785), np.float64(0.0012653907115265123), np.float64(0.0013190584578383873), np.float64(0.001349187574721061), np.float64(0.0013552404073699903), np.float64(0.0013371089428431612), np.float64(0.0012951167375545968), np.float64(0.0012300131434024857), np.float64(0.001142959935566805), np.float64(0.001035510580603711), np.float64(0.0009095825147980428), np.float64(0.0007674229274673939), np.float64(0.0006115686598155027), np.float64(0.00044480093494087274), np.float64(0.00027009572684469417), np.float64(9.057065410428511e-05), np.float64(-9.057065410427358e-05), np.float64(-0.00027009572684468284), np.float64(-0.000444800934940862), np.float64(-0.0006115686598154912), np.float64(-0.0007674229274673831), np.float64(-0.0009095825147980331), np.float64(-0.0010355105806037015), np.float64(-0.0011429599355667962), np.float64(-0.0012300131434024777), np.float64(-0.0012951167375545895), np.float64(-0.0013371089428431547), np.float64(-0.0013552404073699847), np.float64(-0.0013491875747210559), np.float64(-0.001319058457838383), np.float64(-0.0012653907115265093), np.float64(-0.0011891420379897821), np.float64(-0.0010916730966138296), np.float64(-0.0009747232229665874), np.float64(-0.0008403793903138836), np.float64(-0.000691038967532073), np.float64(-0.0005293669380036345), np.float64(-0.0003582483429255854), np.float64(-0.00018073679768096842), np.float64(8.722442107428216e-19)],
        },
        "Q2.xy.y180_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0004084791995082303), np.float64(0.0016266274770406525), np.float64(0.0036327069477262255), np.float64(0.006390919075885663), np.float64(0.009852043500748702), np.float64(0.013954316374958102), np.float64(0.018624532541888943), np.float64(0.02377935188340288), np.float64(0.02932678652623065), np.float64(0.035167842367749814), np.float64(0.04119828562809131), np.float64(0.04731050290441048), np.float64(0.053395421534610285), np.float64(0.0593444560015804), np.float64(0.06505144564432253), np.float64(0.07041454909746081), np.float64(0.07533806165281975), np.float64(0.07973412311220877), np.float64(0.08352428565474043), np.float64(0.08664091374005267), np.float64(0.08902839106612878), np.float64(0.09064411304352453)] + [0.09145924707527617] * 2 + [np.float64(0.09064411304352453), np.float64(0.08902839106612878), np.float64(0.08664091374005267), np.float64(0.08352428565474045), np.float64(0.07973412311220877), np.float64(0.07533806165281977), np.float64(0.07041454909746084), np.float64(0.06505144564432253), np.float64(0.059344456001580406), np.float64(0.053395421534610285), np.float64(0.04731050290441048), np.float64(0.04119828562809131), np.float64(0.03516784236774982), np.float64(0.029326786526230678), np.float64(0.023779351883402907), np.float64(0.018624532541888967), np.float64(0.013954316374958121), np.float64(0.009852043500748692), np.float64(0.006390919075885674), np.float64(0.0036327069477262307), np.float64(0.0016266274770406575), np.float64(0.00040847919950823535), np.float64(-5.34095540380503e-35)],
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
            "samples": [np.float64(0.0), np.float64(0.00027690113899722933), np.float64(0.0011026632486036071), np.float64(0.0024625505844105356), np.float64(0.0043322959246942135), np.float64(0.0066785336195621875), np.float64(0.009459395001766138), np.float64(0.012625255534060803), np.float64(0.01611962036024676), np.float64(0.019880132457217682), np.float64(0.023839685397514923), np.float64(0.027927620865115348), np.float64(0.03207098955475463), np.float64(0.036195852954007936), np.float64(0.04022860277779574), np.float64(0.04409727450997496), np.float64(0.0477328316118343), np.float64(0.051070397480763155), np.float64(0.05405041317476208), np.float64(0.056619700243173754), np.float64(0.05873240969739488), np.float64(0.06035084018716382), np.float64(0.06144611078204935)] + [0.06199867635233828] * 2 + [np.float64(0.06144611078204935), np.float64(0.06035084018716382), np.float64(0.05873240969739488), np.float64(0.05661970024317377), np.float64(0.05405041317476207), np.float64(0.05107039748076316), np.float64(0.047732831611834316), np.float64(0.044097274509974964), np.float64(0.04022860277779575), np.float64(0.036195852954007936), np.float64(0.03207098955475463), np.float64(0.027927620865115348), np.float64(0.023839685397514927), np.float64(0.0198801324572177), np.float64(0.016119620360246778), np.float64(0.01262525553406082), np.float64(0.009459395001766152), np.float64(0.006678533619562181), np.float64(0.00433229592469422), np.float64(0.002462550584410539), np.float64(0.0011026632486036106), np.float64(0.00027690113899723275), np.float64(0.0)],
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
            "samples": [np.float64(0.0), np.float64(0.0001940630641164329), np.float64(0.0007727891964891382), np.float64(0.0017258510155756452), np.float64(0.003036241110635903), np.float64(0.004680575539379843), np.float64(0.006629511114971525), np.float64(0.008848269035893372), np.float64(0.011297255514483188), np.float64(0.013932768329012966), np.float64(0.01670777669087096), np.float64(0.019572760510098656), np.float64(0.02247659408256921), np.float64(0.02536745842938878), np.float64(0.028193766007802525), np.float64(0.030905081292117186), np.float64(0.03345302079685192), np.float64(0.03579211648118292), np.float64(0.037880627127209104), np.float64(0.03968128321297438), np.float64(0.04116195198796995), np.float64(0.042296210882828325), np.float64(0.04306381902069965)] + [0.04345107841617865] * 2 + [np.float64(0.04306381902069965), np.float64(0.042296210882828325), np.float64(0.04116195198796995), np.float64(0.039681283212974386), np.float64(0.0378806271272091), np.float64(0.035792116481182926), np.float64(0.033453020796851925), np.float64(0.030905081292117192), np.float64(0.028193766007802528), np.float64(0.02536745842938878), np.float64(0.02247659408256921), np.float64(0.019572760510098656), np.float64(0.01670777669087096), np.float64(0.013932768329012978), np.float64(0.0112972555144832), np.float64(0.008848269035893384), np.float64(0.006629511114971534), np.float64(0.004680575539379838), np.float64(0.003036241110635908), np.float64(0.0017258510155756476), np.float64(0.0007727891964891406), np.float64(0.00019406306411643532), np.float64(0.0)],
        },
        "Q3.xy.x90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.00037208453403439625), np.float64(-0.0007375292107441025), np.float64(-0.0010898126612156889), np.float64(-0.0014226483789297401), np.float64(-0.0017300969026186241), np.float64(-0.002006671806093523), np.float64(-0.002247437603649744), np.float64(-0.0024480978239260513), np.float64(-0.002605071680537883), np.float64(-0.0027155579712952235), np.float64(-0.002777585065722037), np.float64(-0.00279004608884883), np.float64(-0.002752718673422696), np.float64(-0.002666268928056218), np.float64(-0.0025322395505034934), np.float64(-0.0023530222981821658), np.float64(-0.0021318153072056437), np.float64(-0.0018725660215683948), np.float64(-0.001579900750914346), np.float64(-0.0012590421139316865), np.float64(-0.0009157158405986533), np.float64(-0.0005560485963964284), np.float64(-0.00018645865181847243), np.float64(0.00018645865181847175), np.float64(0.0005560485963964279), np.float64(0.0009157158405986538), np.float64(0.001259042113931685), np.float64(0.0015799007509143443), np.float64(0.0018725660215683953), np.float64(0.0021318153072056433), np.float64(0.0023530222981821653), np.float64(0.0025322395505034934), np.float64(0.002666268928056218), np.float64(0.002752718673422696), np.float64(0.00279004608884883), np.float64(0.002777585065722037), np.float64(0.0027155579712952235), np.float64(0.0026050716805378843), np.float64(0.002448097823926052), np.float64(0.0022474376036497453), np.float64(0.0020066718060935238), np.float64(0.0017300969026186235), np.float64(0.0014226483789297412), np.float64(0.0010898126612156902), np.float64(0.0007375292107441035), np.float64(0.0003720845340343971), np.float64(-1.7956973061530465e-18)],
        },
        "Q3.xy.y90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00037208453403439625), np.float64(0.0007375292107441025), np.float64(0.0010898126612156889), np.float64(0.0014226483789297403), np.float64(0.0017300969026186244), np.float64(0.0020066718060935233), np.float64(0.0022474376036497445), np.float64(0.002448097823926052), np.float64(0.002605071680537884), np.float64(0.0027155579712952243), np.float64(0.0027775850657220384), np.float64(0.002790046088848831), np.float64(0.0027527186734226977), np.float64(0.00266626892805622), np.float64(0.002532239550503495), np.float64(0.002353022298182168), np.float64(0.002131815307205646), np.float64(0.0018725660215683972), np.float64(0.0015799007509143485), np.float64(0.001259042113931689), np.float64(0.0009157158405986559), np.float64(0.000556048596396431), np.float64(0.00018645865181847509), np.float64(-0.0001864586518184691), np.float64(-0.0005560485963964253), np.float64(-0.0009157158405986512), np.float64(-0.0012590421139316824), np.float64(-0.001579900750914342), np.float64(-0.001872566021568393), np.float64(-0.002131815307205641), np.float64(-0.002353022298182163), np.float64(-0.0025322395505034917), np.float64(-0.0026662689280562164), np.float64(-0.0027527186734226943), np.float64(-0.0027900460888488285), np.float64(-0.002777585065722036), np.float64(-0.0027155579712952226), np.float64(-0.0026050716805378835), np.float64(-0.0024480978239260513), np.float64(-0.002247437603649745), np.float64(-0.0020066718060935233), np.float64(-0.0017300969026186233), np.float64(-0.001422648378929741), np.float64(-0.0010898126612156902), np.float64(-0.0007375292107441035), np.float64(-0.0003720845340343971), np.float64(1.7956973061530465e-18)],
        },
        "Q3.xy.y90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00019406306411643288), np.float64(0.0007727891964891382), np.float64(0.0017258510155756452), np.float64(0.003036241110635903), np.float64(0.004680575539379843), np.float64(0.006629511114971525), np.float64(0.008848269035893372), np.float64(0.011297255514483188), np.float64(0.013932768329012966), np.float64(0.01670777669087096), np.float64(0.019572760510098656), np.float64(0.02247659408256921), np.float64(0.02536745842938878), np.float64(0.028193766007802525), np.float64(0.030905081292117186), np.float64(0.03345302079685192), np.float64(0.03579211648118292), np.float64(0.037880627127209104), np.float64(0.03968128321297438), np.float64(0.04116195198796995), np.float64(0.042296210882828325), np.float64(0.04306381902069965)] + [0.04345107841617865] * 2 + [np.float64(0.04306381902069965), np.float64(0.042296210882828325), np.float64(0.04116195198796995), np.float64(0.039681283212974386), np.float64(0.0378806271272091), np.float64(0.035792116481182926), np.float64(0.033453020796851925), np.float64(0.030905081292117192), np.float64(0.028193766007802528), np.float64(0.02536745842938878), np.float64(0.02247659408256921), np.float64(0.019572760510098656), np.float64(0.01670777669087096), np.float64(0.013932768329012978), np.float64(0.0112972555144832), np.float64(0.008848269035893384), np.float64(0.006629511114971534), np.float64(0.004680575539379838), np.float64(0.003036241110635908), np.float64(0.0017258510155756476), np.float64(0.0007727891964891406), np.float64(0.00019406306411643535), np.float64(-1.0995474791089267e-34)],
        },
        "Q3.xy.-x90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.00019406306411643285), np.float64(-0.0007727891964891381), np.float64(-0.001725851015575645), np.float64(-0.003036241110635903), np.float64(-0.004680575539379843), np.float64(-0.006629511114971525), np.float64(-0.008848269035893372), np.float64(-0.011297255514483188), np.float64(-0.013932768329012966), np.float64(-0.01670777669087096), np.float64(-0.019572760510098656), np.float64(-0.02247659408256921), np.float64(-0.02536745842938878), np.float64(-0.028193766007802525), np.float64(-0.030905081292117186), np.float64(-0.03345302079685192), np.float64(-0.03579211648118292), np.float64(-0.037880627127209104), np.float64(-0.03968128321297438), np.float64(-0.04116195198796995), np.float64(-0.042296210882828325), np.float64(-0.04306381902069965)] + [-0.04345107841617865] * 2 + [np.float64(-0.04306381902069965), np.float64(-0.042296210882828325), np.float64(-0.04116195198796995), np.float64(-0.039681283212974386), np.float64(-0.0378806271272091), np.float64(-0.035792116481182926), np.float64(-0.033453020796851925), np.float64(-0.030905081292117192), np.float64(-0.028193766007802528), np.float64(-0.02536745842938878), np.float64(-0.02247659408256921), np.float64(-0.019572760510098656), np.float64(-0.01670777669087096), np.float64(-0.013932768329012978), np.float64(-0.0112972555144832), np.float64(-0.008848269035893384), np.float64(-0.006629511114971534), np.float64(-0.004680575539379838), np.float64(-0.003036241110635908), np.float64(-0.0017258510155756478), np.float64(-0.0007727891964891407), np.float64(-0.00019406306411643538), np.float64(2.1990949582178534e-34)],
        },
        "Q3.xy.-x90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00037208453403439625), np.float64(0.0007375292107441026), np.float64(0.001089812661215689), np.float64(0.0014226483789297405), np.float64(0.0017300969026186248), np.float64(0.0020066718060935238), np.float64(0.002247437603649745), np.float64(0.0024480978239260526), np.float64(0.0026050716805378848), np.float64(0.0027155579712952256), np.float64(0.0027775850657220397), np.float64(0.0027900460888488324), np.float64(0.002752718673422699), np.float64(0.0026662689280562216), np.float64(0.0025322395505034973), np.float64(0.0023530222981821697), np.float64(0.002131815307205648), np.float64(0.0018725660215683994), np.float64(0.0015799007509143508), np.float64(0.0012590421139316915), np.float64(0.0009157158405986585), np.float64(0.0005560485963964337), np.float64(0.00018645865181847774), np.float64(-0.00018645865181846644), np.float64(-0.0005560485963964225), np.float64(-0.0009157158405986486), np.float64(-0.00125904211393168), np.float64(-0.0015799007509143396), np.float64(-0.0018725660215683907), np.float64(-0.002131815307205639), np.float64(-0.0023530222981821614), np.float64(-0.0025322395505034895), np.float64(-0.0026662689280562146), np.float64(-0.002752718673422693), np.float64(-0.002790046088848827), np.float64(-0.0027775850657220345), np.float64(-0.0027155579712952213), np.float64(-0.0026050716805378826), np.float64(-0.002448097823926051), np.float64(-0.0022474376036497445), np.float64(-0.002006671806093523), np.float64(-0.0017300969026186228), np.float64(-0.0014226483789297408), np.float64(-0.00108981266121569), np.float64(-0.0007375292107441034), np.float64(-0.0003720845340343971), np.float64(1.7956973061530465e-18)],
        },
        "Q3.xy.-y90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.00037208453403439625), np.float64(-0.0007375292107441025), np.float64(-0.0010898126612156889), np.float64(-0.00142264837892974), np.float64(-0.001730096902618624), np.float64(-0.0020066718060935225), np.float64(-0.0022474376036497436), np.float64(-0.0024480978239260504), np.float64(-0.002605071680537882), np.float64(-0.0027155579712952226), np.float64(-0.002777585065722036), np.float64(-0.0027900460888488285), np.float64(-0.0027527186734226943), np.float64(-0.0026662689280562164), np.float64(-0.0025322395505034917), np.float64(-0.0023530222981821636), np.float64(-0.0021318153072056416), np.float64(-0.0018725660215683925), np.float64(-0.0015799007509143437), np.float64(-0.001259042113931684), np.float64(-0.0009157158405986507), np.float64(-0.0005560485963964258), np.float64(-0.00018645865181846977), np.float64(0.0001864586518184744), np.float64(0.0005560485963964305), np.float64(0.0009157158405986564), np.float64(0.0012590421139316876), np.float64(0.0015799007509143467), np.float64(0.0018725660215683977), np.float64(0.0021318153072056455), np.float64(0.0023530222981821675), np.float64(0.002532239550503495), np.float64(0.00266626892805622), np.float64(0.0027527186734226977), np.float64(0.002790046088848831), np.float64(0.0027775850657220384), np.float64(0.0027155579712952243), np.float64(0.002605071680537885), np.float64(0.002448097823926053), np.float64(0.0022474376036497458), np.float64(0.002006671806093524), np.float64(0.0017300969026186237), np.float64(0.0014226483789297414), np.float64(0.0010898126612156902), np.float64(0.0007375292107441035), np.float64(0.0003720845340343971), np.float64(-1.7956973061530465e-18)],
        },
        "Q3.xy.-y90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.00019406306411643294), np.float64(-0.0007727891964891382), np.float64(-0.0017258510155756452), np.float64(-0.003036241110635903), np.float64(-0.004680575539379843), np.float64(-0.006629511114971525), np.float64(-0.008848269035893372), np.float64(-0.011297255514483188), np.float64(-0.013932768329012966), np.float64(-0.01670777669087096), np.float64(-0.019572760510098656), np.float64(-0.02247659408256921), np.float64(-0.02536745842938878), np.float64(-0.028193766007802525), np.float64(-0.030905081292117186), np.float64(-0.03345302079685192), np.float64(-0.03579211648118292), np.float64(-0.037880627127209104), np.float64(-0.03968128321297438), np.float64(-0.04116195198796995), np.float64(-0.042296210882828325), np.float64(-0.04306381902069965)] + [-0.04345107841617865] * 2 + [np.float64(-0.04306381902069965), np.float64(-0.042296210882828325), np.float64(-0.04116195198796995), np.float64(-0.039681283212974386), np.float64(-0.0378806271272091), np.float64(-0.035792116481182926), np.float64(-0.033453020796851925), np.float64(-0.030905081292117192), np.float64(-0.028193766007802528), np.float64(-0.02536745842938878), np.float64(-0.02247659408256921), np.float64(-0.019572760510098656), np.float64(-0.01670777669087096), np.float64(-0.013932768329012978), np.float64(-0.0112972555144832), np.float64(-0.008848269035893384), np.float64(-0.006629511114971534), np.float64(-0.004680575539379838), np.float64(-0.003036241110635908), np.float64(-0.0017258510155756476), np.float64(-0.0007727891964891406), np.float64(-0.0001940630641164353), np.float64(-1.0995474791089267e-34)],
        },
        "Q3.xy.x180_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0003881261282328658), np.float64(0.0015455783929782764), np.float64(0.0034517020311512904), np.float64(0.006072482221271806), np.float64(0.009361151078759686), np.float64(0.01325902222994305), np.float64(0.017696538071786744), np.float64(0.022594511028966376), np.float64(0.027865536658025932), np.float64(0.03341555338174192), np.float64(0.03914552102019731), np.float64(0.04495318816513842), np.float64(0.05073491685877756), np.float64(0.05638753201560505), np.float64(0.06181016258423437), np.float64(0.06690604159370384), np.float64(0.07158423296236584), np.float64(0.07576125425441821), np.float64(0.07936256642594876), np.float64(0.0823239039759399), np.float64(0.08459242176565665), np.float64(0.0861276380413993)] + [0.0869021568323573] * 2 + [np.float64(0.0861276380413993), np.float64(0.08459242176565665), np.float64(0.0823239039759399), np.float64(0.07936256642594877), np.float64(0.0757612542544182), np.float64(0.07158423296236585), np.float64(0.06690604159370385), np.float64(0.061810162584234385), np.float64(0.056387532015605056), np.float64(0.05073491685877756), np.float64(0.04495318816513842), np.float64(0.03914552102019731), np.float64(0.03341555338174192), np.float64(0.027865536658025956), np.float64(0.0225945110289664), np.float64(0.01769653807178677), np.float64(0.013259022229943069), np.float64(0.009361151078759676), np.float64(0.006072482221271816), np.float64(0.003451702031151295), np.float64(0.0015455783929782811), np.float64(0.00038812612823287064), np.float64(0.0)],
        },
        "Q3.xy.x180_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.0007441690680687925), np.float64(-0.001475058421488205), np.float64(-0.0021796253224313777), np.float64(-0.0028452967578594802), np.float64(-0.0034601938052372483), np.float64(-0.004013343612187046), np.float64(-0.004494875207299488), np.float64(-0.004896195647852103), np.float64(-0.005210143361075766), np.float64(-0.005431115942590447), np.float64(-0.005555170131444074), np.float64(-0.00558009217769766), np.float64(-0.005505437346845392), np.float64(-0.005332537856112436), np.float64(-0.005064479101006987), np.float64(-0.0047060445963643316), np.float64(-0.0042636306144112875), np.float64(-0.0037451320431367897), np.float64(-0.003159801501828692), np.float64(-0.002518084227863373), np.float64(-0.0018314316811973066), np.float64(-0.0011120971927928568), np.float64(-0.00037291730363694486), np.float64(0.0003729173036369435), np.float64(0.0011120971927928557), np.float64(0.0018314316811973077), np.float64(0.00251808422786337), np.float64(0.0031598015018286887), np.float64(0.0037451320431367906), np.float64(0.004263630614411287), np.float64(0.004706044596364331), np.float64(0.005064479101006987), np.float64(0.005332537856112436), np.float64(0.005505437346845392), np.float64(0.00558009217769766), np.float64(0.005555170131444074), np.float64(0.005431115942590447), np.float64(0.005210143361075769), np.float64(0.004896195647852104), np.float64(0.004494875207299491), np.float64(0.0040133436121870475), np.float64(0.003460193805237247), np.float64(0.0028452967578594824), np.float64(0.0021796253224313803), np.float64(0.001475058421488207), np.float64(0.0007441690680687942), np.float64(-3.591394612306093e-18)],
        },
        "Q3.xy.y180_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0007441690680687925), np.float64(0.001475058421488205), np.float64(0.0021796253224313777), np.float64(0.0028452967578594807), np.float64(0.0034601938052372487), np.float64(0.004013343612187047), np.float64(0.004494875207299489), np.float64(0.004896195647852104), np.float64(0.005210143361075768), np.float64(0.005431115942590449), np.float64(0.005555170131444077), np.float64(0.005580092177697662), np.float64(0.0055054373468453955), np.float64(0.00533253785611244), np.float64(0.00506447910100699), np.float64(0.004706044596364336), np.float64(0.004263630614411292), np.float64(0.0037451320431367945), np.float64(0.003159801501828697), np.float64(0.002518084227863378), np.float64(0.0018314316811973118), np.float64(0.001112097192792862), np.float64(0.00037291730363695017), np.float64(-0.0003729173036369382), np.float64(-0.0011120971927928505), np.float64(-0.0018314316811973025), np.float64(-0.0025180842278633648), np.float64(-0.003159801501828684), np.float64(-0.003745132043136786), np.float64(-0.004263630614411282), np.float64(-0.004706044596364326), np.float64(-0.005064479101006983), np.float64(-0.005332537856112433), np.float64(-0.0055054373468453885), np.float64(-0.005580092177697657), np.float64(-0.005555170131444072), np.float64(-0.005431115942590445), np.float64(-0.005210143361075767), np.float64(-0.004896195647852103), np.float64(-0.00449487520729949), np.float64(-0.004013343612187047), np.float64(-0.0034601938052372465), np.float64(-0.002845296757859482), np.float64(-0.0021796253224313803), np.float64(-0.001475058421488207), np.float64(-0.0007441690680687942), np.float64(3.591394612306093e-18)],
        },
        "Q3.xy.y180_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00038812612823286576), np.float64(0.0015455783929782764), np.float64(0.0034517020311512904), np.float64(0.006072482221271806), np.float64(0.009361151078759686), np.float64(0.01325902222994305), np.float64(0.017696538071786744), np.float64(0.022594511028966376), np.float64(0.027865536658025932), np.float64(0.03341555338174192), np.float64(0.03914552102019731), np.float64(0.04495318816513842), np.float64(0.05073491685877756), np.float64(0.05638753201560505), np.float64(0.06181016258423437), np.float64(0.06690604159370384), np.float64(0.07158423296236584), np.float64(0.07576125425441821), np.float64(0.07936256642594876), np.float64(0.0823239039759399), np.float64(0.08459242176565665), np.float64(0.0861276380413993)] + [0.0869021568323573] * 2 + [np.float64(0.0861276380413993), np.float64(0.08459242176565665), np.float64(0.0823239039759399), np.float64(0.07936256642594877), np.float64(0.0757612542544182), np.float64(0.07158423296236585), np.float64(0.06690604159370385), np.float64(0.061810162584234385), np.float64(0.056387532015605056), np.float64(0.05073491685877756), np.float64(0.04495318816513842), np.float64(0.03914552102019731), np.float64(0.03341555338174192), np.float64(0.027865536658025956), np.float64(0.0225945110289664), np.float64(0.01769653807178677), np.float64(0.013259022229943069), np.float64(0.009361151078759676), np.float64(0.006072482221271816), np.float64(0.003451702031151295), np.float64(0.0015455783929782811), np.float64(0.0003881261282328707), np.float64(-2.1990949582178534e-34)],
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
            "samples": [np.float64(0.0), np.float64(0.0003711481703781277), np.float64(0.0014779695336194568), np.float64(0.003300712836275855), np.float64(0.00580685118092983), np.float64(0.008951662469449513), np.float64(0.012679027469889309), np.float64(0.016922431265513446), np.float64(0.021606150215060925), np.float64(0.026646603242917698), np.float64(0.0319538433453911), np.float64(0.037433162697121665), np.float64(0.042986782714470276), np.float64(0.04851559891665962), np.float64(0.05392094944758156), np.float64(0.05910637569895665), np.float64(0.0639793436164841), np.float64(0.06845289497223285), np.float64(0.07244719913627919), np.float64(0.07589097765618885), np.float64(0.07872277622268946), np.float64(0.08089206132327524), np.float64(0.08236012201393493)] + [0.08310076071686469] * 2 + [np.float64(0.08236012201393493), np.float64(0.08089206132327524), np.float64(0.07872277622268946), np.float64(0.07589097765618887), np.float64(0.07244719913627919), np.float64(0.06845289497223286), np.float64(0.06397934361648411), np.float64(0.059106375698956666), np.float64(0.053920949447581565), np.float64(0.04851559891665962), np.float64(0.042986782714470276), np.float64(0.037433162697121665), np.float64(0.03195384334539111), np.float64(0.02664660324291772), np.float64(0.02160615021506095), np.float64(0.01692243126551347), np.float64(0.012679027469889328), np.float64(0.008951662469449504), np.float64(0.00580685118092984), np.float64(0.0033007128362758592), np.float64(0.0014779695336194613), np.float64(0.00037114817037813236), np.float64(0.0)],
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
            "samples": [np.float64(0.0), np.float64(0.00019745524350880072), np.float64(0.0007862973805369904), np.float64(0.001756018509199369), np.float64(0.003089313932981837), np.float64(0.004762390963460641), np.float64(0.006745393501390958), np.float64(0.009002934819505216), np.float64(0.011494729039499526), np.float64(0.01417631003448638), np.float64(0.016999824928082403), np.float64(0.019914888030121078), np.float64(0.02286947997048739), np.float64(0.025810875986009917), np.float64(0.02868658679510869), np.float64(0.0314452952702685), np.float64(0.0340377721933951), np.float64(0.03641775475237837), np.float64(0.03854277210207043), np.float64(0.04037490325752341), np.float64(0.04188145379486429), np.float64(0.043035539284063354), np.float64(0.04381656504222505)] + [0.04421059364619216] * 2 + [np.float64(0.04381656504222505), np.float64(0.043035539284063354), np.float64(0.04188145379486429), np.float64(0.04037490325752342), np.float64(0.038542772102070424), np.float64(0.03641775475237838), np.float64(0.034037772193395106), np.float64(0.03144529527026851), np.float64(0.028686586795108698), np.float64(0.025810875986009917), np.float64(0.02286947997048739), np.float64(0.019914888030121078), np.float64(0.016999824928082406), np.float64(0.014176310034486392), np.float64(0.011494729039499538), np.float64(0.009002934819505228), np.float64(0.006745393501390968), np.float64(0.004762390963460637), np.float64(0.0030893139329818417), np.float64(0.0017560185091993713), np.float64(0.0007862973805369929), np.float64(0.00019745524350880318), np.float64(0.0)],
        },
        "Q4.xy.x90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(8.736657445485908e-05), np.float64(0.00017317409031881862), np.float64(0.0002558913104384685), np.float64(0.0003340421440611662), np.float64(0.00040623198770948707), np.float64(0.0004711726119133178), np.float64(0.0005277051496952688), np.float64(0.0005748207765793407), np.float64(0.0006116787130875974), np.float64(0.000637621228469868), np.float64(0.0006521853779245666), np.float64(0.0006551112638596429), np.float64(0.0006463466737712698), np.float64(0.0006260480119772116), np.float64(0.0005945775085780671), np.float64(0.0005524967554525445), np.float64(0.00050055668463708), np.float64(0.0004396841679258588), np.float64(0.0003709654768216895), np.float64(0.00029562689799530177), np.float64(0.0002150128501706563), np.float64(0.00013056189294096706), np.float64(4.3781055638677286e-05), np.float64(-4.378105563867713e-05), np.float64(-0.0001305618929409669), np.float64(-0.00021501285017065642), np.float64(-0.00029562689799530133), np.float64(-0.00037096547682168913), np.float64(-0.00043968416792585885), np.float64(-0.0005005566846370799), np.float64(-0.0005524967554525445), np.float64(-0.0005945775085780671), np.float64(-0.0006260480119772116), np.float64(-0.0006463466737712698), np.float64(-0.0006551112638596429), np.float64(-0.0006521853779245666), np.float64(-0.000637621228469868), np.float64(-0.0006116787130875976), np.float64(-0.000574820776579341), np.float64(-0.0005277051496952692), np.float64(-0.00047117261191331804), np.float64(-0.0004062319877094869), np.float64(-0.0003340421440611665), np.float64(-0.0002558913104384688), np.float64(-0.00017317409031881886), np.float64(-8.736657445485927e-05), np.float64(4.2163516095486876e-19)],
        },
        "Q4.xy.y90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-8.736657445485906e-05), np.float64(-0.00017317409031881857), np.float64(-0.0002558913104384684), np.float64(-0.00033404214406116604), np.float64(-0.0004062319877094868), np.float64(-0.0004711726119133174), np.float64(-0.0005277051496952683), np.float64(-0.0005748207765793401), np.float64(-0.0006116787130875965), np.float64(-0.0006376212284698669), np.float64(-0.0006521853779245655), np.float64(-0.0006551112638596415), np.float64(-0.0006463466737712682), np.float64(-0.0006260480119772098), np.float64(-0.0005945775085780652), np.float64(-0.0005524967554525424), np.float64(-0.0005005566846370777), np.float64(-0.0004396841679258564), np.float64(-0.000370965476821687), np.float64(-0.0002956268979952992), np.float64(-0.00021501285017065368), np.float64(-0.00013056189294096437), np.float64(-4.3781055638674576e-05), np.float64(4.378105563867984e-05), np.float64(0.00013056189294096958), np.float64(0.00021501285017065905), np.float64(0.0002956268979953039), np.float64(0.0003709654768216916), np.float64(0.00043968416792586123), np.float64(0.0005005566846370821), np.float64(0.0005524967554525465), np.float64(0.0005945775085780691), np.float64(0.0006260480119772133), np.float64(0.0006463466737712714), np.float64(0.0006551112638596443), np.float64(0.0006521853779245678), np.float64(0.0006376212284698691), np.float64(0.0006116787130875985), np.float64(0.0005748207765793416), np.float64(0.0005277051496952697), np.float64(0.00047117261191331847), np.float64(0.0004062319877094872), np.float64(0.00033404214406116664), np.float64(0.0002558913104384689), np.float64(0.00017317409031881892), np.float64(8.736657445485928e-05), np.float64(-4.2163516095486876e-19)],
        },
        "Q4.xy.y90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00019745524350880072), np.float64(0.0007862973805369904), np.float64(0.001756018509199369), np.float64(0.003089313932981837), np.float64(0.004762390963460641), np.float64(0.006745393501390958), np.float64(0.009002934819505216), np.float64(0.011494729039499526), np.float64(0.01417631003448638), np.float64(0.016999824928082403), np.float64(0.019914888030121078), np.float64(0.02286947997048739), np.float64(0.025810875986009917), np.float64(0.02868658679510869), np.float64(0.0314452952702685), np.float64(0.0340377721933951), np.float64(0.03641775475237837), np.float64(0.03854277210207043), np.float64(0.04037490325752341), np.float64(0.04188145379486429), np.float64(0.043035539284063354), np.float64(0.04381656504222505)] + [0.04421059364619216] * 2 + [np.float64(0.04381656504222505), np.float64(0.043035539284063354), np.float64(0.04188145379486429), np.float64(0.04037490325752342), np.float64(0.038542772102070424), np.float64(0.03641775475237838), np.float64(0.034037772193395106), np.float64(0.03144529527026851), np.float64(0.028686586795108698), np.float64(0.025810875986009917), np.float64(0.02286947997048739), np.float64(0.019914888030121078), np.float64(0.016999824928082406), np.float64(0.014176310034486392), np.float64(0.011494729039499538), np.float64(0.009002934819505228), np.float64(0.006745393501390968), np.float64(0.004762390963460637), np.float64(0.0030893139329818417), np.float64(0.0017560185091993713), np.float64(0.0007862973805369929), np.float64(0.00019745524350880318), np.float64(2.5817707513567956e-35)],
        },
        "Q4.xy.-x90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.00019745524350880072), np.float64(-0.0007862973805369904), np.float64(-0.001756018509199369), np.float64(-0.003089313932981837), np.float64(-0.004762390963460641), np.float64(-0.006745393501390958), np.float64(-0.009002934819505216), np.float64(-0.011494729039499526), np.float64(-0.01417631003448638), np.float64(-0.016999824928082403), np.float64(-0.019914888030121078), np.float64(-0.02286947997048739), np.float64(-0.025810875986009917), np.float64(-0.02868658679510869), np.float64(-0.0314452952702685), np.float64(-0.0340377721933951), np.float64(-0.03641775475237837), np.float64(-0.03854277210207043), np.float64(-0.04037490325752341), np.float64(-0.04188145379486429), np.float64(-0.043035539284063354), np.float64(-0.04381656504222505)] + [-0.04421059364619216] * 2 + [np.float64(-0.04381656504222505), np.float64(-0.043035539284063354), np.float64(-0.04188145379486429), np.float64(-0.04037490325752342), np.float64(-0.038542772102070424), np.float64(-0.03641775475237838), np.float64(-0.034037772193395106), np.float64(-0.03144529527026851), np.float64(-0.028686586795108698), np.float64(-0.025810875986009917), np.float64(-0.02286947997048739), np.float64(-0.019914888030121078), np.float64(-0.016999824928082406), np.float64(-0.014176310034486392), np.float64(-0.011494729039499538), np.float64(-0.009002934819505228), np.float64(-0.006745393501390968), np.float64(-0.004762390963460637), np.float64(-0.0030893139329818417), np.float64(-0.0017560185091993713), np.float64(-0.0007862973805369929), np.float64(-0.00019745524350880318), np.float64(-5.163541502713591e-35)],
        },
        "Q4.xy.-x90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-8.736657445485905e-05), np.float64(-0.0001731740903188185), np.float64(-0.0002558913104384683), np.float64(-0.0003340421440611658), np.float64(-0.00040623198770948647), np.float64(-0.000471172611913317), np.float64(-0.0005277051496952677), np.float64(-0.0005748207765793393), np.float64(-0.0006116787130875956), np.float64(-0.000637621228469866), np.float64(-0.0006521853779245643), np.float64(-0.0006551112638596401), np.float64(-0.0006463466737712667), np.float64(-0.0006260480119772081), np.float64(-0.0005945775085780632), np.float64(-0.0005524967554525403), np.float64(-0.0005005566846370755), np.float64(-0.0004396841679258541), np.float64(-0.0003709654768216846), np.float64(-0.0002956268979952966), np.float64(-0.00021501285017065105), np.float64(-0.0001305618929409617), np.float64(-4.378105563867187e-05), np.float64(4.3781055638682544e-05), np.float64(0.00013056189294097226), np.float64(0.00021501285017066167), np.float64(0.0002956268979953065), np.float64(0.00037096547682169406), np.float64(0.00043968416792586356), np.float64(0.0005005566846370843), np.float64(0.0005524967554525486), np.float64(0.000594577508578071), np.float64(0.000626048011977215), np.float64(0.0006463466737712729), np.float64(0.0006551112638596457), np.float64(0.000652185377924569), np.float64(0.0006376212284698701), np.float64(0.0006116787130875993), np.float64(0.0005748207765793424), np.float64(0.0005277051496952702), np.float64(0.00047117261191331885), np.float64(0.0004062319877094875), np.float64(0.00033404214406116686), np.float64(0.000255891310438469), np.float64(0.00017317409031881897), np.float64(8.73665744548593e-05), np.float64(-4.2163516095486876e-19)],
        },
        "Q4.xy.-y90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(8.736657445485909e-05), np.float64(0.00017317409031881867), np.float64(0.0002558913104384686), np.float64(0.00033404214406116637), np.float64(0.00040623198770948734), np.float64(0.00047117261191331826), np.float64(0.0005277051496952694), np.float64(0.0005748207765793414), np.float64(0.0006116787130875982), np.float64(0.0006376212284698691), np.float64(0.0006521853779245678), np.float64(0.0006551112638596443), np.float64(0.0006463466737712714), np.float64(0.0006260480119772133), np.float64(0.0005945775085780691), np.float64(0.0005524967554525465), np.float64(0.0005005566846370823), np.float64(0.0004396841679258612), np.float64(0.000370965476821692), np.float64(0.0002956268979953043), np.float64(0.00021501285017065894), np.float64(0.00013056189294096974), np.float64(4.3781055638679997e-05), np.float64(-4.378105563867442e-05), np.float64(-0.0001305618929409642), np.float64(-0.0002150128501706538), np.float64(-0.0002956268979952988), np.float64(-0.00037096547682168664), np.float64(-0.00043968416792585646), np.float64(-0.0005005566846370776), np.float64(-0.0005524967554525424), np.float64(-0.0005945775085780652), np.float64(-0.0006260480119772098), np.float64(-0.0006463466737712682), np.float64(-0.0006551112638596415), np.float64(-0.0006521853779245655), np.float64(-0.0006376212284698669), np.float64(-0.0006116787130875967), np.float64(-0.0005748207765793403), np.float64(-0.0005277051496952686), np.float64(-0.0004711726119133176), np.float64(-0.00040623198770948664), np.float64(-0.0003340421440611663), np.float64(-0.00025589131043846867), np.float64(-0.0001731740903188188), np.float64(-8.736657445485925e-05), np.float64(4.2163516095486876e-19)],
        },
        "Q4.xy.-y90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.00019745524350880072), np.float64(-0.0007862973805369904), np.float64(-0.001756018509199369), np.float64(-0.003089313932981837), np.float64(-0.004762390963460641), np.float64(-0.006745393501390958), np.float64(-0.009002934819505216), np.float64(-0.011494729039499526), np.float64(-0.01417631003448638), np.float64(-0.016999824928082403), np.float64(-0.019914888030121078), np.float64(-0.02286947997048739), np.float64(-0.025810875986009917), np.float64(-0.02868658679510869), np.float64(-0.0314452952702685), np.float64(-0.0340377721933951), np.float64(-0.03641775475237837), np.float64(-0.03854277210207043), np.float64(-0.04037490325752341), np.float64(-0.04188145379486429), np.float64(-0.043035539284063354), np.float64(-0.04381656504222505)] + [-0.04421059364619216] * 2 + [np.float64(-0.04381656504222505), np.float64(-0.043035539284063354), np.float64(-0.04188145379486429), np.float64(-0.04037490325752342), np.float64(-0.038542772102070424), np.float64(-0.03641775475237838), np.float64(-0.034037772193395106), np.float64(-0.03144529527026851), np.float64(-0.028686586795108698), np.float64(-0.025810875986009917), np.float64(-0.02286947997048739), np.float64(-0.019914888030121078), np.float64(-0.016999824928082406), np.float64(-0.014176310034486392), np.float64(-0.011494729039499538), np.float64(-0.009002934819505228), np.float64(-0.006745393501390968), np.float64(-0.004762390963460637), np.float64(-0.0030893139329818417), np.float64(-0.0017560185091993713), np.float64(-0.0007862973805369929), np.float64(-0.00019745524350880318), np.float64(2.5817707513567956e-35)],
        },
        "Q4.xy.x180_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00039491048701760143), np.float64(0.0015725947610739808), np.float64(0.003512037018398738), np.float64(0.006178627865963674), np.float64(0.009524781926921282), np.float64(0.013490787002781916), np.float64(0.018005869639010432), np.float64(0.02298945807899905), np.float64(0.02835262006897276), np.float64(0.033999649856164806), np.float64(0.039829776060242156), np.float64(0.04573895994097478), np.float64(0.05162175197201983), np.float64(0.05737317359021738), np.float64(0.062890590540537), np.float64(0.0680755443867902), np.float64(0.07283550950475674), np.float64(0.07708554420414086), np.float64(0.08074980651504682), np.float64(0.08376290758972858), np.float64(0.08607107856812671), np.float64(0.0876331300844501)] + [0.08842118729238432] * 2 + [np.float64(0.0876331300844501), np.float64(0.08607107856812671), np.float64(0.08376290758972858), np.float64(0.08074980651504685), np.float64(0.07708554420414085), np.float64(0.07283550950475676), np.float64(0.06807554438679021), np.float64(0.06289059054053701), np.float64(0.057373173590217395), np.float64(0.05162175197201983), np.float64(0.04573895994097478), np.float64(0.039829776060242156), np.float64(0.03399964985616481), np.float64(0.028352620068972784), np.float64(0.022989458078999075), np.float64(0.018005869639010456), np.float64(0.013490787002781937), np.float64(0.009524781926921274), np.float64(0.0061786278659636835), np.float64(0.0035120370183987426), np.float64(0.0015725947610739858), np.float64(0.00039491048701760636), np.float64(0.0)],
        },
        "Q4.xy.x180_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00017473314890971816), np.float64(0.00034634818063763724), np.float64(0.000511782620876937), np.float64(0.0006680842881223324), np.float64(0.0008124639754189741), np.float64(0.0009423452238266356), np.float64(0.0010554102993905377), np.float64(0.0011496415531586815), np.float64(0.0012233574261751947), np.float64(0.001275242456939736), np.float64(0.0013043707558491333), np.float64(0.0013102225277192858), np.float64(0.0012926933475425396), np.float64(0.0012520960239544231), np.float64(0.0011891550171561343), np.float64(0.001104993510905089), np.float64(0.00100111336927416), np.float64(0.0008793683358517176), np.float64(0.000741930953643379), np.float64(0.0005912537959906035), np.float64(0.0004300257003413126), np.float64(0.0002611237858819341), np.float64(8.756211127735457e-05), np.float64(-8.756211127735426e-05), np.float64(-0.0002611237858819338), np.float64(-0.00043002570034131283), np.float64(-0.0005912537959906027), np.float64(-0.0007419309536433783), np.float64(-0.0008793683358517177), np.float64(-0.0010011133692741597), np.float64(-0.001104993510905089), np.float64(-0.0011891550171561343), np.float64(-0.0012520960239544231), np.float64(-0.0012926933475425396), np.float64(-0.0013102225277192858), np.float64(-0.0013043707558491333), np.float64(-0.001275242456939736), np.float64(-0.0012233574261751952), np.float64(-0.001149641553158682), np.float64(-0.0010554102993905383), np.float64(-0.0009423452238266361), np.float64(-0.0008124639754189738), np.float64(-0.000668084288122333), np.float64(-0.0005117826208769376), np.float64(-0.0003463481806376377), np.float64(-0.00017473314890971854), np.float64(8.432703219097375e-19)],
        },
        "Q4.xy.y180_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.00017473314890971813), np.float64(-0.00034634818063763713), np.float64(-0.0005117826208769368), np.float64(-0.0006680842881223321), np.float64(-0.0008124639754189736), np.float64(-0.0009423452238266348), np.float64(-0.0010554102993905366), np.float64(-0.0011496415531586802), np.float64(-0.001223357426175193), np.float64(-0.0012752424569397339), np.float64(-0.001304370755849131), np.float64(-0.001310222527719283), np.float64(-0.0012926933475425363), np.float64(-0.0012520960239544197), np.float64(-0.0011891550171561304), np.float64(-0.0011049935109050848), np.float64(-0.0010011133692741554), np.float64(-0.0008793683358517128), np.float64(-0.000741930953643374), np.float64(-0.0005912537959905984), np.float64(-0.00043002570034130736), np.float64(-0.00026112378588192875), np.float64(-8.756211127734915e-05), np.float64(8.756211127735968e-05), np.float64(0.00026112378588193916), np.float64(0.0004300257003413181), np.float64(0.0005912537959906078), np.float64(0.0007419309536433832), np.float64(0.0008793683358517225), np.float64(0.0010011133692741643), np.float64(0.001104993510905093), np.float64(0.0011891550171561382), np.float64(0.0012520960239544266), np.float64(0.0012926933475425428), np.float64(0.0013102225277192886), np.float64(0.0013043707558491357), np.float64(0.0012752424569397382), np.float64(0.001223357426175197), np.float64(0.0011496415531586832), np.float64(0.0010554102993905394), np.float64(0.0009423452238266369), np.float64(0.0008124639754189744), np.float64(0.0006680842881223333), np.float64(0.0005117826208769378), np.float64(0.00034634818063763783), np.float64(0.00017473314890971856), np.float64(-8.432703219097375e-19)],
        },
        "Q4.xy.y180_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00039491048701760143), np.float64(0.0015725947610739808), np.float64(0.003512037018398738), np.float64(0.006178627865963674), np.float64(0.009524781926921282), np.float64(0.013490787002781916), np.float64(0.018005869639010432), np.float64(0.02298945807899905), np.float64(0.02835262006897276), np.float64(0.033999649856164806), np.float64(0.039829776060242156), np.float64(0.04573895994097478), np.float64(0.05162175197201983), np.float64(0.05737317359021738), np.float64(0.062890590540537), np.float64(0.0680755443867902), np.float64(0.07283550950475674), np.float64(0.07708554420414086), np.float64(0.08074980651504682), np.float64(0.08376290758972858), np.float64(0.08607107856812671), np.float64(0.0876331300844501)] + [0.08842118729238432] * 2 + [np.float64(0.0876331300844501), np.float64(0.08607107856812671), np.float64(0.08376290758972858), np.float64(0.08074980651504685), np.float64(0.07708554420414085), np.float64(0.07283550950475676), np.float64(0.06807554438679021), np.float64(0.06289059054053701), np.float64(0.057373173590217395), np.float64(0.05162175197201983), np.float64(0.04573895994097478), np.float64(0.039829776060242156), np.float64(0.03399964985616481), np.float64(0.028352620068972784), np.float64(0.022989458078999075), np.float64(0.018005869639010456), np.float64(0.013490787002781937), np.float64(0.009524781926921274), np.float64(0.0061786278659636835), np.float64(0.0035120370183987426), np.float64(0.0015725947610739858), np.float64(0.00039491048701760636), np.float64(5.163541502713591e-35)],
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
        "Q5.xy.EF_x180.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0001989501037032827), np.float64(0.000792250145499334), np.float64(0.0017693126720867613), np.float64(0.0031127019795315724), np.float64(0.00479844525381693), np.float64(0.006796460366277215), np.float64(0.009071092689896712), np.float64(0.0115817513569734), np.float64(0.014283633604114679), np.float64(0.01712852427861153), np.float64(0.02006565623898086), np.float64(0.02304261629580792), np.float64(0.026006280526353145), np.float64(0.028903762272211933), np.float64(0.031683355902986834), np.float64(0.03429545950448686), np.float64(0.03669346002606137), np.float64(0.038834565091593186), np.float64(0.04068056663046414), np.float64(0.042198522701480536), np.float64(0.043361345342594004), np.float64(0.04414828395622611)] + [0.04454529560417367] * 2 + [np.float64(0.04414828395622611), np.float64(0.043361345342594004), np.float64(0.042198522701480536), np.float64(0.040680566630464154), np.float64(0.03883456509159318), np.float64(0.03669346002606138), np.float64(0.03429545950448687), np.float64(0.031683355902986834), np.float64(0.02890376227221194), np.float64(0.026006280526353145), np.float64(0.02304261629580792), np.float64(0.02006565623898086), np.float64(0.017128524278611532), np.float64(0.014283633604114691), np.float64(0.011581751356973412), np.float64(0.009071092689896726), np.float64(0.0067964603662772245), np.float64(0.004798445253816925), np.float64(0.003112701979531577), np.float64(0.0017693126720867637), np.float64(0.0007922501454993365), np.float64(0.00019895010370328517), np.float64(0.0)],
        },
        "Q5.xy.EF_x180.wf.Q": {
            "type": "arbitrary",
            "samples": [0.0] * 48,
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
            "samples": [np.float64(0.0), np.float64(0.0001794146524619752), np.float64(0.0007144569511243081), np.float64(0.0015955790534919795), np.float64(0.0028070573147740687), np.float64(0.0043272728766975445), np.float64(0.006129097456545308), np.float64(0.008180377452003956), np.float64(0.01044450772295881), np.float64(0.012881084811086432), np.float64(0.0154466279405256), np.float64(0.018095354933352636), np.float64(0.02077999919363103), np.float64(0.023452653180935715), np.float64(0.026065623321546876), np.float64(0.028572281101402905), np.float64(0.03092789515303845), np.float64(0.03309042948789654), np.float64(0.03502129362954024), np.float64(0.03668603126161889), np.float64(0.0380549351016497), np.float64(0.039103577028177364), np.float64(0.03981324400118022)] + [0.040171271996712714] * 2 + [np.float64(0.03981324400118022), np.float64(0.039103577028177364), np.float64(0.0380549351016497), np.float64(0.0366860312616189), np.float64(0.035021293629540234), np.float64(0.03309042948789655), np.float64(0.03092789515303846), np.float64(0.028572281101402912), np.float64(0.02606562332154688), np.float64(0.023452653180935715), np.float64(0.02077999919363103), np.float64(0.018095354933352636), np.float64(0.015446627940525601), np.float64(0.012881084811086442), np.float64(0.01044450772295882), np.float64(0.008180377452003966), np.float64(0.006129097456545316), np.float64(0.00432727287669754), np.float64(0.0028070573147740735), np.float64(0.0015955790534919816), np.float64(0.0007144569511243104), np.float64(0.00017941465246197743), np.float64(0.0)],
        },
        "Q5.xy.x90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-5.292285756869196e-05), np.float64(-0.00010490130549030485), np.float64(-0.0001550077871302852), np.float64(-0.00020234815113672294), np.float64(-0.00024607760759240915), np.float64(-0.00028541580331092214), np.float64(-0.00031966074725772573), np.float64(-0.0003482013375968116), np.float64(-0.0003705282668174394), np.float64(-0.00038624311033873254), np.float64(-0.0003950654364057618), np.float64(-0.0003968378104008563), np.float64(-0.0003915286042680852), np.float64(-0.0003792325609166654), np.float64(-0.00036016910353150154), np.float64(-0.00033467841996125347), np.float64(-0.0003032153920581179), np.float64(-0.00026634147830039925), np.float64(-0.0002247146945526633), np.float64(-0.00017907787175704506), np.float64(-0.00013024540009748864), np.float64(-7.908869618762201e-05), np.float64(-2.6520652620641126e-05), np.float64(2.6520652620641027e-05), np.float64(7.908869618762191e-05), np.float64(0.0001302454000974887), np.float64(0.0001790778717570448), np.float64(0.00022471469455266312), np.float64(0.0002663414783003993), np.float64(0.0003032153920581178), np.float64(0.00033467841996125347), np.float64(0.00036016910353150143), np.float64(0.0003792325609166654), np.float64(0.0003915286042680852), np.float64(0.0003968378104008563), np.float64(0.0003950654364057618), np.float64(0.00038624311033873254), np.float64(0.0003705282668174396), np.float64(0.0003482013375968117), np.float64(0.00031966074725772584), np.float64(0.0002854158033109223), np.float64(0.00024607760759240904), np.float64(0.0002023481511367231), np.float64(0.00015500778713028535), np.float64(0.000104901305490305), np.float64(5.292285756869208e-05), np.float64(-2.5540817765147003e-19)],
        },
        "Q5.xy.y90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(5.2922857568691975e-05), np.float64(0.00010490130549030489), np.float64(0.0001550077871302853), np.float64(0.0002023481511367231), np.float64(0.0002460776075924094), np.float64(0.0002854158033109225), np.float64(0.0003196607472577262), np.float64(0.00034820133759681224), np.float64(0.0003705282668174402), np.float64(0.00038624311033873347), np.float64(0.00039506543640576287), np.float64(0.00039683781040085757), np.float64(0.0003915286042680866), np.float64(0.00037923256091666697), np.float64(0.0003601691035315033), np.float64(0.00033467841996125537), np.float64(0.0003032153920581199), np.float64(0.0002663414783004014), np.float64(0.00022471469455266556), np.float64(0.0001790778717570474), np.float64(0.00013024540009749102), np.float64(7.908869618762445e-05), np.float64(2.6520652620643585e-05), np.float64(-2.6520652620638568e-05), np.float64(-7.908869618761947e-05), np.float64(-0.0001302454000974863), np.float64(-0.00017907787175704248), np.float64(-0.00022471469455266087), np.float64(-0.00026634147830039714), np.float64(-0.0003032153920581158), np.float64(-0.0003346784199612516), np.float64(-0.0003601691035314997), np.float64(-0.00037923256091666383), np.float64(-0.0003915286042680838), np.float64(-0.0003968378104008551), np.float64(-0.0003950654364057607), np.float64(-0.0003862431103387316), np.float64(-0.00037052826681743876), np.float64(-0.00034820133759681104), np.float64(-0.00031966074725772536), np.float64(-0.0002854158033109219), np.float64(-0.00024607760759240877), np.float64(-0.00020234815113672294), np.float64(-0.00015500778713028524), np.float64(-0.00010490130549030496), np.float64(-5.292285756869207e-05), np.float64(2.5540817765147003e-19)],
        },
        "Q5.xy.y90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0001794146524619752), np.float64(0.0007144569511243081), np.float64(0.0015955790534919795), np.float64(0.0028070573147740687), np.float64(0.0043272728766975445), np.float64(0.006129097456545308), np.float64(0.008180377452003956), np.float64(0.01044450772295881), np.float64(0.012881084811086432), np.float64(0.0154466279405256), np.float64(0.018095354933352636), np.float64(0.02077999919363103), np.float64(0.023452653180935715), np.float64(0.026065623321546876), np.float64(0.028572281101402905), np.float64(0.03092789515303845), np.float64(0.03309042948789654), np.float64(0.03502129362954024), np.float64(0.03668603126161889), np.float64(0.0380549351016497), np.float64(0.039103577028177364), np.float64(0.03981324400118022)] + [0.040171271996712714] * 2 + [np.float64(0.03981324400118022), np.float64(0.039103577028177364), np.float64(0.0380549351016497), np.float64(0.0366860312616189), np.float64(0.035021293629540234), np.float64(0.03309042948789655), np.float64(0.03092789515303846), np.float64(0.028572281101402912), np.float64(0.02606562332154688), np.float64(0.023452653180935715), np.float64(0.02077999919363103), np.float64(0.018095354933352636), np.float64(0.015446627940525601), np.float64(0.012881084811086442), np.float64(0.01044450772295882), np.float64(0.008180377452003966), np.float64(0.006129097456545316), np.float64(0.00432727287669754), np.float64(0.0028070573147740735), np.float64(0.0015955790534919816), np.float64(0.0007144569511243104), np.float64(0.00017941465246197743), np.float64(-1.5639240361846567e-35)],
        },
        "Q5.xy.-x90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.0001794146524619752), np.float64(-0.0007144569511243081), np.float64(-0.0015955790534919795), np.float64(-0.0028070573147740687), np.float64(-0.0043272728766975445), np.float64(-0.006129097456545308), np.float64(-0.008180377452003956), np.float64(-0.01044450772295881), np.float64(-0.012881084811086432), np.float64(-0.0154466279405256), np.float64(-0.018095354933352636), np.float64(-0.02077999919363103), np.float64(-0.023452653180935715), np.float64(-0.026065623321546876), np.float64(-0.028572281101402905), np.float64(-0.03092789515303845), np.float64(-0.03309042948789654), np.float64(-0.03502129362954024), np.float64(-0.03668603126161889), np.float64(-0.0380549351016497), np.float64(-0.039103577028177364), np.float64(-0.03981324400118022)] + [-0.040171271996712714] * 2 + [np.float64(-0.03981324400118022), np.float64(-0.039103577028177364), np.float64(-0.0380549351016497), np.float64(-0.0366860312616189), np.float64(-0.035021293629540234), np.float64(-0.03309042948789655), np.float64(-0.03092789515303846), np.float64(-0.028572281101402912), np.float64(-0.02606562332154688), np.float64(-0.023452653180935715), np.float64(-0.02077999919363103), np.float64(-0.018095354933352636), np.float64(-0.015446627940525601), np.float64(-0.012881084811086442), np.float64(-0.01044450772295882), np.float64(-0.008180377452003966), np.float64(-0.006129097456545316), np.float64(-0.00432727287669754), np.float64(-0.0028070573147740735), np.float64(-0.0015955790534919816), np.float64(-0.0007144569511243104), np.float64(-0.00017941465246197743), np.float64(3.1278480723693135e-35)],
        },
        "Q5.xy.-x90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(5.292285756869198e-05), np.float64(0.00010490130549030493), np.float64(0.00015500778713028538), np.float64(0.0002023481511367233), np.float64(0.0002460776075924097), np.float64(0.0002854158033109229), np.float64(0.0003196607472577267), np.float64(0.0003482013375968129), np.float64(0.000370528266817441), np.float64(0.00038624311033873444), np.float64(0.000395065436405764), np.float64(0.00039683781040085887), np.float64(0.0003915286042680881), np.float64(0.0003792325609166686), np.float64(0.00036016910353150507), np.float64(0.00033467841996125727), np.float64(0.000303215392058122), np.float64(0.00026634147830040353), np.float64(0.0002247146945526678), np.float64(0.00017907787175704972), np.float64(0.00013024540009749344), np.float64(7.908869618762689e-05), np.float64(2.6520652620646045e-05), np.float64(-2.6520652620636108e-05), np.float64(-7.908869618761704e-05), np.float64(-0.0001302454000974839), np.float64(-0.00017907787175704015), np.float64(-0.00022471469455265862), np.float64(-0.000266341478300395), np.float64(-0.00030321539205811375), np.float64(-0.0003346784199612497), np.float64(-0.0003601691035314979), np.float64(-0.0003792325609166622), np.float64(-0.00039152860426808233), np.float64(-0.0003968378104008538), np.float64(-0.00039506543640575957), np.float64(-0.00038624311033873065), np.float64(-0.000370528266817438), np.float64(-0.0003482013375968104), np.float64(-0.00031966074725772487), np.float64(-0.00028541580331092154), np.float64(-0.0002460776075924085), np.float64(-0.00020234815113672275), np.float64(-0.00015500778713028516), np.float64(-0.00010490130549030492), np.float64(-5.292285756869206e-05), np.float64(2.5540817765147003e-19)],
        },
        "Q5.xy.-y90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-5.292285756869195e-05), np.float64(-0.00010490130549030481), np.float64(-0.00015500778713028508), np.float64(-0.00020234815113672277), np.float64(-0.0002460776075924089), np.float64(-0.00028541580331092176), np.float64(-0.00031966074725772525), np.float64(-0.00034820133759681093), np.float64(-0.0003705282668174386), np.float64(-0.0003862431103387316), np.float64(-0.0003950654364057607), np.float64(-0.0003968378104008551), np.float64(-0.0003915286042680838), np.float64(-0.00037923256091666383), np.float64(-0.0003601691035314998), np.float64(-0.0003346784199612516), np.float64(-0.0003032153920581159), np.float64(-0.0002663414783003971), np.float64(-0.00022471469455266106), np.float64(-0.00017907787175704273), np.float64(-0.00013024540009748625), np.float64(-7.908869618761957e-05), np.float64(-2.6520652620638666e-05), np.float64(2.6520652620643487e-05), np.float64(7.908869618762435e-05), np.float64(0.00013024540009749108), np.float64(0.00017907787175704714), np.float64(0.00022471469455266537), np.float64(0.00026634147830040147), np.float64(0.0003032153920581198), np.float64(0.00033467841996125537), np.float64(0.00036016910353150317), np.float64(0.00037923256091666697), np.float64(0.0003915286042680866), np.float64(0.00039683781040085757), np.float64(0.00039506543640576287), np.float64(0.00038624311033873347), np.float64(0.0003705282668174404), np.float64(0.00034820133759681234), np.float64(0.00031966074725772633), np.float64(0.0002854158033109227), np.float64(0.0002460776075924093), np.float64(0.00020234815113672326), np.float64(0.00015500778713028546), np.float64(0.00010490130549030504), np.float64(5.29228575686921e-05), np.float64(-2.5540817765147003e-19)],
        },
        "Q5.xy.-y90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.0001794146524619752), np.float64(-0.0007144569511243081), np.float64(-0.0015955790534919795), np.float64(-0.0028070573147740687), np.float64(-0.0043272728766975445), np.float64(-0.006129097456545308), np.float64(-0.008180377452003956), np.float64(-0.01044450772295881), np.float64(-0.012881084811086432), np.float64(-0.0154466279405256), np.float64(-0.018095354933352636), np.float64(-0.02077999919363103), np.float64(-0.023452653180935715), np.float64(-0.026065623321546876), np.float64(-0.028572281101402905), np.float64(-0.03092789515303845), np.float64(-0.03309042948789654), np.float64(-0.03502129362954024), np.float64(-0.03668603126161889), np.float64(-0.0380549351016497), np.float64(-0.039103577028177364), np.float64(-0.03981324400118022)] + [-0.040171271996712714] * 2 + [np.float64(-0.03981324400118022), np.float64(-0.039103577028177364), np.float64(-0.0380549351016497), np.float64(-0.0366860312616189), np.float64(-0.035021293629540234), np.float64(-0.03309042948789655), np.float64(-0.03092789515303846), np.float64(-0.028572281101402912), np.float64(-0.02606562332154688), np.float64(-0.023452653180935715), np.float64(-0.02077999919363103), np.float64(-0.018095354933352636), np.float64(-0.015446627940525601), np.float64(-0.012881084811086442), np.float64(-0.01044450772295882), np.float64(-0.008180377452003966), np.float64(-0.006129097456545316), np.float64(-0.00432727287669754), np.float64(-0.0028070573147740735), np.float64(-0.0015955790534919816), np.float64(-0.0007144569511243104), np.float64(-0.00017941465246197743), np.float64(-1.5639240361846567e-35)],
        },
        "Q5.xy.x180_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0003588293049239504), np.float64(0.0014289139022486163), np.float64(0.003191158106983959), np.float64(0.0056141146295481375), np.float64(0.008654545753395089), np.float64(0.012258194913090615), np.float64(0.016360754904007912), np.float64(0.02088901544591762), np.float64(0.025762169622172863), np.float64(0.0308932558810512), np.float64(0.03619070986670527), np.float64(0.04155999838726206), np.float64(0.04690530636187143), np.float64(0.05213124664309375), np.float64(0.05714456220280581), np.float64(0.0618557903060769), np.float64(0.06618085897579308), np.float64(0.07004258725908048), np.float64(0.07337206252323777), np.float64(0.0761098702032994), np.float64(0.07820715405635473), np.float64(0.07962648800236044)] + [0.08034254399342543] * 2 + [np.float64(0.07962648800236044), np.float64(0.07820715405635473), np.float64(0.0761098702032994), np.float64(0.0733720625232378), np.float64(0.07004258725908047), np.float64(0.0661808589757931), np.float64(0.06185579030607692), np.float64(0.057144562202805824), np.float64(0.05213124664309376), np.float64(0.04690530636187143), np.float64(0.04155999838726206), np.float64(0.03619070986670527), np.float64(0.030893255881051202), np.float64(0.025762169622172884), np.float64(0.02088901544591764), np.float64(0.016360754904007933), np.float64(0.012258194913090633), np.float64(0.00865454575339508), np.float64(0.005614114629548147), np.float64(0.0031911581069839633), np.float64(0.0014289139022486208), np.float64(0.00035882930492395486), np.float64(0.0)],
        },
        "Q5.xy.x180_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.00010584571513738392), np.float64(-0.0002098026109806097), np.float64(-0.0003100155742605704), np.float64(-0.0004046963022734459), np.float64(-0.0004921552151848183), np.float64(-0.0005708316066218443), np.float64(-0.0006393214945154515), np.float64(-0.0006964026751936232), np.float64(-0.0007410565336348788), np.float64(-0.0007724862206774651), np.float64(-0.0007901308728115236), np.float64(-0.0007936756208017126), np.float64(-0.0007830572085361704), np.float64(-0.0007584651218333308), np.float64(-0.0007203382070630031), np.float64(-0.0006693568399225069), np.float64(-0.0006064307841162358), np.float64(-0.0005326829566007985), np.float64(-0.0004494293891053266), np.float64(-0.0003581557435140901), np.float64(-0.0002604908001949773), np.float64(-0.00015817739237524402), np.float64(-5.304130524128225e-05), np.float64(5.3041305241282055e-05), np.float64(0.00015817739237524383), np.float64(0.0002604908001949774), np.float64(0.0003581557435140896), np.float64(0.00044942938910532624), np.float64(0.0005326829566007986), np.float64(0.0006064307841162356), np.float64(0.0006693568399225069), np.float64(0.0007203382070630029), np.float64(0.0007584651218333308), np.float64(0.0007830572085361704), np.float64(0.0007936756208017126), np.float64(0.0007901308728115236), np.float64(0.0007724862206774651), np.float64(0.0007410565336348792), np.float64(0.0006964026751936234), np.float64(0.0006393214945154517), np.float64(0.0005708316066218446), np.float64(0.0004921552151848181), np.float64(0.0004046963022734462), np.float64(0.0003100155742605707), np.float64(0.00020980261098061), np.float64(0.00010584571513738417), np.float64(-5.108163553029401e-19)],
        },
        "Q5.xy.y180_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00010584571513738395), np.float64(0.00020980261098060978), np.float64(0.0003100155742605706), np.float64(0.0004046963022734462), np.float64(0.0004921552151848188), np.float64(0.000570831606621845), np.float64(0.0006393214945154524), np.float64(0.0006964026751936245), np.float64(0.0007410565336348805), np.float64(0.0007724862206774669), np.float64(0.0007901308728115257), np.float64(0.0007936756208017151), np.float64(0.0007830572085361732), np.float64(0.0007584651218333339), np.float64(0.0007203382070630066), np.float64(0.0006693568399225107), np.float64(0.0006064307841162399), np.float64(0.0005326829566008028), np.float64(0.0004494293891053311), np.float64(0.0003581557435140948), np.float64(0.00026049080019498205), np.float64(0.0001581773923752489), np.float64(5.304130524128717e-05), np.float64(-5.3041305241277135e-05), np.float64(-0.00015817739237523895), np.float64(-0.0002604908001949726), np.float64(-0.00035815574351408496), np.float64(-0.00044942938910532174), np.float64(-0.0005326829566007943), np.float64(-0.0006064307841162316), np.float64(-0.0006693568399225032), np.float64(-0.0007203382070629994), np.float64(-0.0007584651218333277), np.float64(-0.0007830572085361676), np.float64(-0.0007936756208017101), np.float64(-0.0007901308728115214), np.float64(-0.0007724862206774632), np.float64(-0.0007410565336348775), np.float64(-0.0006964026751936221), np.float64(-0.0006393214945154507), np.float64(-0.0005708316066218438), np.float64(-0.0004921552151848175), np.float64(-0.0004046963022734459), np.float64(-0.0003100155742605705), np.float64(-0.00020980261098060992), np.float64(-0.00010584571513738414), np.float64(5.108163553029401e-19)],
        },
        "Q5.xy.y180_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0003588293049239504), np.float64(0.0014289139022486163), np.float64(0.003191158106983959), np.float64(0.0056141146295481375), np.float64(0.008654545753395089), np.float64(0.012258194913090615), np.float64(0.016360754904007912), np.float64(0.02088901544591762), np.float64(0.025762169622172863), np.float64(0.0308932558810512), np.float64(0.03619070986670527), np.float64(0.04155999838726206), np.float64(0.04690530636187143), np.float64(0.05213124664309375), np.float64(0.05714456220280581), np.float64(0.0618557903060769), np.float64(0.06618085897579308), np.float64(0.07004258725908048), np.float64(0.07337206252323777), np.float64(0.0761098702032994), np.float64(0.07820715405635473), np.float64(0.07962648800236044)] + [0.08034254399342543] * 2 + [np.float64(0.07962648800236044), np.float64(0.07820715405635473), np.float64(0.0761098702032994), np.float64(0.0733720625232378), np.float64(0.07004258725908047), np.float64(0.0661808589757931), np.float64(0.06185579030607692), np.float64(0.057144562202805824), np.float64(0.05213124664309376), np.float64(0.04690530636187143), np.float64(0.04155999838726206), np.float64(0.03619070986670527), np.float64(0.030893255881051202), np.float64(0.025762169622172884), np.float64(0.02088901544591764), np.float64(0.016360754904007933), np.float64(0.012258194913090633), np.float64(0.00865454575339508), np.float64(0.005614114629548147), np.float64(0.0031911581069839633), np.float64(0.0014289139022486208), np.float64(0.00035882930492395486), np.float64(-3.1278480723693135e-35)],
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
        "Q5.resonator.readout_GEF.wf.I": {
            "type": "constant",
            "sample": 0.004631604876615553,
        },
        "Q5.resonator.readout_GEF.wf.Q": {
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
        "Q6.xy.EF_x180.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0003741886115289183), np.float64(0.0014900770414782538), np.float64(0.003327752234379667), np.float64(0.0058544208328805015), np.float64(0.009024994375982618), np.float64(0.01278289390369708), np.float64(0.017061059609925527), np.float64(0.021783147526288692), np.float64(0.02686489188205073), np.float64(0.0322156088287943), np.float64(0.037739814695843935), np.float64(0.04333892989863128), np.float64(0.048913038093717075), np.float64(0.054362669188306935), np.float64(0.059590574386413755), np.float64(0.06450346159592596), np.float64(0.06901366022820132), np.float64(0.07304068568179832), np.float64(0.07651267559209547), np.float64(0.07936767221689062), np.float64(0.08155472807377812), np.float64(0.08303481509917951)] + [0.0837815211050626] * 2 + [np.float64(0.08303481509917951), np.float64(0.08155472807377812), np.float64(0.07936767221689062), np.float64(0.0765126755920955), np.float64(0.0730406856817983), np.float64(0.06901366022820134), np.float64(0.06450346159592597), np.float64(0.05959057438641377), np.float64(0.05436266918830694), np.float64(0.048913038093717075), np.float64(0.04333892989863128), np.float64(0.037739814695843935), np.float64(0.032215608828794304), np.float64(0.026864891882050754), np.float64(0.021783147526288717), np.float64(0.01706105960992555), np.float64(0.012782893903697098), np.float64(0.00902499437598261), np.float64(0.005854420832880511), np.float64(0.0033277522343796717), np.float64(0.0014900770414782584), np.float64(0.00037418861152892295), np.float64(0.0)],
        },
        "Q6.xy.EF_x180.wf.Q": {
            "type": "arbitrary",
            "samples": [0.0] * 48,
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
            "samples": [np.float64(0.0), np.float64(0.00020853932465522086), np.float64(0.0008304359094320266), np.float64(0.001854591995042068), np.float64(0.0032627314918749276), np.float64(0.005029726117250178), np.float64(0.00712404381021712), np.float64(0.009508311421929448), np.float64(0.012139981640371812), np.float64(0.014972092248150682), np.float64(0.01795410416437629), np.float64(0.021032803315758426), np.float64(0.02415325024300494), np.float64(0.027259760496774352), np.float64(0.030296898327993545), np.float64(0.033210465940113294), np.float64(0.035948470650071625), np.float64(0.03846205269895479), np.float64(0.04070635715555262), np.float64(0.04264133435366853), np.float64(0.044232454579361716), np.float64(0.04545132425451033), np.float64(0.046276192620885795)] + [0.04669233988294864] * 2 + [np.float64(0.046276192620885795), np.float64(0.04545132425451033), np.float64(0.044232454579361716), np.float64(0.042641334353668535), np.float64(0.04070635715555261), np.float64(0.0384620526989548), np.float64(0.03594847065007164), np.float64(0.0332104659401133), np.float64(0.03029689832799355), np.float64(0.027259760496774352), np.float64(0.02415325024300494), np.float64(0.021032803315758426), np.float64(0.01795410416437629), np.float64(0.014972092248150694), np.float64(0.012139981640371826), np.float64(0.00950831142192946), np.float64(0.00712404381021713), np.float64(0.005029726117250173), np.float64(0.0032627314918749328), np.float64(0.0018545919950420707), np.float64(0.0008304359094320292), np.float64(0.00020853932465522343), np.float64(0.0)],
        },
        "Q6.xy.x90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(6.151391106999364e-05), np.float64(0.00012193010493965165), np.float64(0.00018017045319808377), np.float64(0.0002351956554508788), np.float64(0.0002860237856602643), np.float64(0.0003317478146385133), np.float64(0.0003715517960052862), np.float64(0.00040472542677011945), np.float64(0.0004306767227061165), np.float64(0.0004489425823225019), np.float64(0.0004591970509216951), np.float64(0.00046125713726861056), np.float64(0.0004550860790735832), np.float64(0.0004407939990162983), np.float64(0.00041863593960396396), np.float64(0.0003890073119317273), np.float64(0.0003524368395623147), np.float64(0.00030957712344152887), np.float64(0.00026119299621891085), np.float64(0.0002081478737909893), np.float64(0.00015138834762415266), np.float64(9.192729280750684e-05), np.float64(3.08257932729129e-05), np.float64(-3.082579327291278e-05), np.float64(-9.192729280750673e-05), np.float64(-0.0001513883476241527), np.float64(-0.000208147873790989), np.float64(-0.0002611929962189106), np.float64(-0.00030957712344152887), np.float64(-0.00035243683956231466), np.float64(-0.00038900731193172727), np.float64(-0.00041863593960396396), np.float64(-0.0004407939990162983), np.float64(-0.0004550860790735832), np.float64(-0.00046125713726861056), np.float64(-0.0004591970509216951), np.float64(-0.0004489425823225019), np.float64(-0.0004306767227061166), np.float64(-0.00040472542677011955), np.float64(-0.0003715517960052864), np.float64(-0.00033174781463851346), np.float64(-0.0002860237856602642), np.float64(-0.00023519565545087898), np.float64(-0.00018017045319808394), np.float64(-0.00012193010493965182), np.float64(-6.151391106999377e-05), np.float64(2.968690023249246e-19)],
        },
        "Q6.xy.y90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-6.151391106999362e-05), np.float64(-0.00012193010493965159), np.float64(-0.00018017045319808367), np.float64(-0.0002351956554508786), np.float64(-0.000286023785660264), np.float64(-0.00033174781463851286), np.float64(-0.0003715517960052856), np.float64(-0.0004047254267701187), np.float64(-0.00043067672270611556), np.float64(-0.0004489425823225008), np.float64(-0.0004591970509216938), np.float64(-0.0004612571372686091), np.float64(-0.0004550860790735815), np.float64(-0.0004407939990162965), np.float64(-0.0004186359396039619), np.float64(-0.0003890073119317251), np.float64(-0.0003524368395623124), np.float64(-0.0003095771234415264), np.float64(-0.00026119299621890825), np.float64(-0.00020814787379098659), np.float64(-0.00015138834762414986), np.float64(-9.192729280750401e-05), np.float64(-3.082579327291004e-05), np.float64(3.082579327291564e-05), np.float64(9.192729280750956e-05), np.float64(0.0001513883476241555), np.float64(0.0002081478737909917), np.float64(0.0002611929962189132), np.float64(0.00030957712344153136), np.float64(0.000352436839562317), np.float64(0.0003890073119317295), np.float64(0.000418635939603966), np.float64(0.00044079399901630017), np.float64(0.00045508607907358486), np.float64(0.000461257137268612), np.float64(0.0004591970509216964), np.float64(0.00044894258232250296), np.float64(0.0004306767227061175), np.float64(0.0004047254267701203), np.float64(0.000371551796005287), np.float64(0.0003317478146385139), np.float64(0.00028602378566026454), np.float64(0.00023519565545087917), np.float64(0.00018017045319808405), np.float64(0.00012193010493965188), np.float64(6.151391106999379e-05), np.float64(-2.968690023249246e-19)],
        },
        "Q6.xy.y90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00020853932465522086), np.float64(0.0008304359094320266), np.float64(0.001854591995042068), np.float64(0.0032627314918749276), np.float64(0.005029726117250178), np.float64(0.00712404381021712), np.float64(0.009508311421929448), np.float64(0.012139981640371812), np.float64(0.014972092248150682), np.float64(0.01795410416437629), np.float64(0.021032803315758426), np.float64(0.02415325024300494), np.float64(0.027259760496774352), np.float64(0.030296898327993545), np.float64(0.033210465940113294), np.float64(0.035948470650071625), np.float64(0.03846205269895479), np.float64(0.04070635715555262), np.float64(0.04264133435366853), np.float64(0.044232454579361716), np.float64(0.04545132425451033), np.float64(0.046276192620885795)] + [0.04669233988294864] * 2 + [np.float64(0.046276192620885795), np.float64(0.04545132425451033), np.float64(0.044232454579361716), np.float64(0.042641334353668535), np.float64(0.04070635715555261), np.float64(0.0384620526989548), np.float64(0.03594847065007164), np.float64(0.0332104659401133), np.float64(0.03029689832799355), np.float64(0.027259760496774352), np.float64(0.02415325024300494), np.float64(0.021032803315758426), np.float64(0.01795410416437629), np.float64(0.014972092248150694), np.float64(0.012139981640371826), np.float64(0.00950831142192946), np.float64(0.00712404381021713), np.float64(0.005029726117250173), np.float64(0.0032627314918749328), np.float64(0.0018545919950420707), np.float64(0.0008304359094320292), np.float64(0.00020853932465522343), np.float64(1.8177983673164355e-35)],
        },
        "Q6.xy.-x90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.00020853932465522086), np.float64(-0.0008304359094320266), np.float64(-0.001854591995042068), np.float64(-0.0032627314918749276), np.float64(-0.005029726117250178), np.float64(-0.00712404381021712), np.float64(-0.009508311421929448), np.float64(-0.012139981640371812), np.float64(-0.014972092248150682), np.float64(-0.01795410416437629), np.float64(-0.021032803315758426), np.float64(-0.02415325024300494), np.float64(-0.027259760496774352), np.float64(-0.030296898327993545), np.float64(-0.033210465940113294), np.float64(-0.035948470650071625), np.float64(-0.03846205269895479), np.float64(-0.04070635715555262), np.float64(-0.04264133435366853), np.float64(-0.044232454579361716), np.float64(-0.04545132425451033), np.float64(-0.046276192620885795)] + [-0.04669233988294864] * 2 + [np.float64(-0.046276192620885795), np.float64(-0.04545132425451033), np.float64(-0.044232454579361716), np.float64(-0.042641334353668535), np.float64(-0.04070635715555261), np.float64(-0.0384620526989548), np.float64(-0.03594847065007164), np.float64(-0.0332104659401133), np.float64(-0.03029689832799355), np.float64(-0.027259760496774352), np.float64(-0.02415325024300494), np.float64(-0.021032803315758426), np.float64(-0.01795410416437629), np.float64(-0.014972092248150694), np.float64(-0.012139981640371826), np.float64(-0.00950831142192946), np.float64(-0.00712404381021713), np.float64(-0.005029726117250173), np.float64(-0.0032627314918749328), np.float64(-0.0018545919950420707), np.float64(-0.0008304359094320292), np.float64(-0.00020853932465522343), np.float64(-3.635596734632871e-35)],
        },
        "Q6.xy.-x90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-6.151391106999361e-05), np.float64(-0.00012193010493965154), np.float64(-0.00018017045319808356), np.float64(-0.0002351956554508784), np.float64(-0.00028602378566026373), np.float64(-0.00033174781463851243), np.float64(-0.00037155179600528504), np.float64(-0.000404725426770118), np.float64(-0.00043067672270611463), np.float64(-0.00044894258232249965), np.float64(-0.0004591970509216925), np.float64(-0.0004612571372686076), np.float64(-0.0004550860790735798), np.float64(-0.00044079399901629464), np.float64(-0.0004186359396039599), np.float64(-0.00038900731193172294), np.float64(-0.00035243683956231), np.float64(-0.0003095771234415239), np.float64(-0.00026119299621890564), np.float64(-0.00020814787379098388), np.float64(-0.0001513883476241471), np.float64(-9.192729280750118e-05), np.float64(-3.082579327290718e-05), np.float64(3.08257932729185e-05), np.float64(9.19272928075124e-05), np.float64(0.00015138834762415827), np.float64(0.00020814787379099442), np.float64(0.0002611929962189158), np.float64(0.00030957712344153386), np.float64(0.0003524368395623194), np.float64(0.00038900731193173166), np.float64(0.00041863593960396803), np.float64(0.000440793999016302), np.float64(0.00045508607907358655), np.float64(0.00046125713726861354), np.float64(0.0004591970509216977), np.float64(0.0004489425823225041), np.float64(0.00043067672270611843), np.float64(0.000404725426770121), np.float64(0.00037155179600528753), np.float64(0.00033174781463851433), np.float64(0.0002860237856602648), np.float64(0.0002351956554508794), np.float64(0.00018017045319808415), np.float64(0.00012193010493965193), np.float64(6.15139110699938e-05), np.float64(-2.968690023249246e-19)],
        },
        "Q6.xy.-y90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(6.151391106999365e-05), np.float64(0.0001219301049396517), np.float64(0.00018017045319808388), np.float64(0.00023519565545087898), np.float64(0.00028602378566026465), np.float64(0.00033174781463851373), np.float64(0.00037155179600528677), np.float64(0.0004047254267701202), np.float64(0.0004306767227061174), np.float64(0.00044894258232250296), np.float64(0.0004591970509216964), np.float64(0.000461257137268612), np.float64(0.00045508607907358486), np.float64(0.00044079399901630017), np.float64(0.000418635939603966), np.float64(0.00038900731193172955), np.float64(0.00035243683956231705), np.float64(0.00030957712344153136), np.float64(0.00026119299621891345), np.float64(0.000208147873790992), np.float64(0.00015138834762415545), np.float64(9.192729280750967e-05), np.float64(3.082579327291576e-05), np.float64(-3.082579327290992e-05), np.float64(-9.19272928075039e-05), np.float64(-0.00015138834762414992), np.float64(-0.0002081478737909863), np.float64(-0.000261192996218908), np.float64(-0.0003095771234415264), np.float64(-0.00035243683956231233), np.float64(-0.00038900731193172505), np.float64(-0.0004186359396039619), np.float64(-0.0004407939990162965), np.float64(-0.0004550860790735815), np.float64(-0.0004612571372686091), np.float64(-0.0004591970509216938), np.float64(-0.0004489425823225008), np.float64(-0.00043067672270611566), np.float64(-0.0004047254267701188), np.float64(-0.0003715517960052858), np.float64(-0.000331747814638513), np.float64(-0.0002860237856602639), np.float64(-0.0002351956554508788), np.float64(-0.00018017045319808383), np.float64(-0.00012193010493965177), np.float64(-6.151391106999376e-05), np.float64(2.968690023249246e-19)],
        },
        "Q6.xy.-y90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.00020853932465522086), np.float64(-0.0008304359094320266), np.float64(-0.001854591995042068), np.float64(-0.0032627314918749276), np.float64(-0.005029726117250178), np.float64(-0.00712404381021712), np.float64(-0.009508311421929448), np.float64(-0.012139981640371812), np.float64(-0.014972092248150682), np.float64(-0.01795410416437629), np.float64(-0.021032803315758426), np.float64(-0.02415325024300494), np.float64(-0.027259760496774352), np.float64(-0.030296898327993545), np.float64(-0.033210465940113294), np.float64(-0.035948470650071625), np.float64(-0.03846205269895479), np.float64(-0.04070635715555262), np.float64(-0.04264133435366853), np.float64(-0.044232454579361716), np.float64(-0.04545132425451033), np.float64(-0.046276192620885795)] + [-0.04669233988294864] * 2 + [np.float64(-0.046276192620885795), np.float64(-0.04545132425451033), np.float64(-0.044232454579361716), np.float64(-0.042641334353668535), np.float64(-0.04070635715555261), np.float64(-0.0384620526989548), np.float64(-0.03594847065007164), np.float64(-0.0332104659401133), np.float64(-0.03029689832799355), np.float64(-0.027259760496774352), np.float64(-0.02415325024300494), np.float64(-0.021032803315758426), np.float64(-0.01795410416437629), np.float64(-0.014972092248150694), np.float64(-0.012139981640371826), np.float64(-0.00950831142192946), np.float64(-0.00712404381021713), np.float64(-0.005029726117250173), np.float64(-0.0032627314918749328), np.float64(-0.0018545919950420707), np.float64(-0.0008304359094320292), np.float64(-0.00020853932465522343), np.float64(1.8177983673164355e-35)],
        },
        "Q6.xy.x180_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0004170786493104417), np.float64(0.0016608718188640531), np.float64(0.003709183990084136), np.float64(0.006525462983749855), np.float64(0.010059452234500357), np.float64(0.01424808762043424), np.float64(0.019016622843858896), np.float64(0.024279963280743624), np.float64(0.029944184496301363), np.float64(0.03590820832875258), np.float64(0.04206560663151685), np.float64(0.04830650048600988), np.float64(0.054519520993548704), np.float64(0.06059379665598709), np.float64(0.06642093188022659), np.float64(0.07189694130014325), np.float64(0.07692410539790959), np.float64(0.08141271431110524), np.float64(0.08528266870733706), np.float64(0.08846490915872343), np.float64(0.09090264850902066), np.float64(0.09255238524177159)] + [0.09338467976589727] * 2 + [np.float64(0.09255238524177159), np.float64(0.09090264850902066), np.float64(0.08846490915872343), np.float64(0.08528266870733707), np.float64(0.08141271431110522), np.float64(0.0769241053979096), np.float64(0.07189694130014328), np.float64(0.0664209318802266), np.float64(0.0605937966559871), np.float64(0.054519520993548704), np.float64(0.04830650048600988), np.float64(0.04206560663151685), np.float64(0.03590820832875258), np.float64(0.029944184496301388), np.float64(0.024279963280743652), np.float64(0.01901662284385892), np.float64(0.01424808762043426), np.float64(0.010059452234500346), np.float64(0.0065254629837498655), np.float64(0.0037091839900841414), np.float64(0.0016608718188640583), np.float64(0.00041707864931044686), np.float64(0.0)],
        },
        "Q6.xy.x180_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00012302782213998727), np.float64(0.0002438602098793033), np.float64(0.00036034090639616755), np.float64(0.0004703913109017576), np.float64(0.0005720475713205287), np.float64(0.0006634956292770266), np.float64(0.0007431035920105723), np.float64(0.0008094508535402389), np.float64(0.000861353445412233), np.float64(0.0008978851646450038), np.float64(0.0009183941018433902), np.float64(0.0009225142745372211), np.float64(0.0009101721581471664), np.float64(0.0008815879980325966), np.float64(0.0008372718792079279), np.float64(0.0007780146238634547), np.float64(0.0007048736791246294), np.float64(0.0006191542468830577), np.float64(0.0005223859924378217), np.float64(0.0004162957475819786), np.float64(0.0003027766952483053), np.float64(0.00018385458561501368), np.float64(6.16515865458258e-05), np.float64(-6.165158654582556e-05), np.float64(-0.00018385458561501346), np.float64(-0.0003027766952483054), np.float64(-0.000416295747581978), np.float64(-0.0005223859924378212), np.float64(-0.0006191542468830577), np.float64(-0.0007048736791246293), np.float64(-0.0007780146238634545), np.float64(-0.0008372718792079279), np.float64(-0.0008815879980325966), np.float64(-0.0009101721581471664), np.float64(-0.0009225142745372211), np.float64(-0.0009183941018433902), np.float64(-0.0008978851646450038), np.float64(-0.0008613534454122332), np.float64(-0.0008094508535402391), np.float64(-0.0007431035920105728), np.float64(-0.0006634956292770269), np.float64(-0.0005720475713205284), np.float64(-0.00047039131090175797), np.float64(-0.0003603409063961679), np.float64(-0.00024386020987930365), np.float64(-0.00012302782213998754), np.float64(5.937380046498492e-19)],
        },
        "Q6.xy.y180_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.00012302782213998725), np.float64(-0.00024386020987930319), np.float64(-0.00036034090639616733), np.float64(-0.0004703913109017572), np.float64(-0.000572047571320528), np.float64(-0.0006634956292770257), np.float64(-0.0007431035920105712), np.float64(-0.0008094508535402374), np.float64(-0.0008613534454122311), np.float64(-0.0008978851646450016), np.float64(-0.0009183941018433876), np.float64(-0.0009225142745372182), np.float64(-0.000910172158147163), np.float64(-0.000881587998032593), np.float64(-0.0008372718792079238), np.float64(-0.0007780146238634502), np.float64(-0.0007048736791246248), np.float64(-0.0006191542468830528), np.float64(-0.0005223859924378165), np.float64(-0.00041629574758197317), np.float64(-0.00030277669524829973), np.float64(-0.00018385458561500802), np.float64(-6.165158654582008e-05), np.float64(6.165158654583128e-05), np.float64(0.00018385458561501913), np.float64(0.000302776695248311), np.float64(0.0004162957475819834), np.float64(0.0005223859924378264), np.float64(0.0006191542468830627), np.float64(0.000704873679124634), np.float64(0.000778014623863459), np.float64(0.000837271879207932), np.float64(0.0008815879980326003), np.float64(0.0009101721581471697), np.float64(0.000922514274537224), np.float64(0.0009183941018433928), np.float64(0.0008978851646450059), np.float64(0.000861353445412235), np.float64(0.0008094508535402406), np.float64(0.000743103592010574), np.float64(0.0006634956292770278), np.float64(0.0005720475713205291), np.float64(0.00047039131090175835), np.float64(0.0003603409063961681), np.float64(0.00024386020987930376), np.float64(0.00012302782213998757), np.float64(-5.937380046498492e-19)],
        },
        "Q6.xy.y180_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0004170786493104417), np.float64(0.0016608718188640531), np.float64(0.003709183990084136), np.float64(0.006525462983749855), np.float64(0.010059452234500357), np.float64(0.01424808762043424), np.float64(0.019016622843858896), np.float64(0.024279963280743624), np.float64(0.029944184496301363), np.float64(0.03590820832875258), np.float64(0.04206560663151685), np.float64(0.04830650048600988), np.float64(0.054519520993548704), np.float64(0.06059379665598709), np.float64(0.06642093188022659), np.float64(0.07189694130014325), np.float64(0.07692410539790959), np.float64(0.08141271431110524), np.float64(0.08528266870733706), np.float64(0.08846490915872343), np.float64(0.09090264850902066), np.float64(0.09255238524177159)] + [0.09338467976589727] * 2 + [np.float64(0.09255238524177159), np.float64(0.09090264850902066), np.float64(0.08846490915872343), np.float64(0.08528266870733707), np.float64(0.08141271431110522), np.float64(0.0769241053979096), np.float64(0.07189694130014328), np.float64(0.0664209318802266), np.float64(0.0605937966559871), np.float64(0.054519520993548704), np.float64(0.04830650048600988), np.float64(0.04206560663151685), np.float64(0.03590820832875258), np.float64(0.029944184496301388), np.float64(0.024279963280743652), np.float64(0.01901662284385892), np.float64(0.01424808762043426), np.float64(0.010059452234500346), np.float64(0.0065254629837498655), np.float64(0.0037091839900841414), np.float64(0.0016608718188640583), np.float64(0.00041707864931044686), np.float64(3.635596734632871e-35)],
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
        "Q6.resonator.readout_GEF.wf.I": {
            "type": "constant",
            "sample": 0.003886960664630562,
        },
        "Q6.resonator.readout_GEF.wf.Q": {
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
            "cosine": [(np.float64(0.4636203362543203), 1500)],
            "sine": [(np.float64(-0.8860339631252466), 1500)],
        },
        "Q1.resonator.readout.iw2": {
            "cosine": [(np.float64(0.8860339631252466), 1500)],
            "sine": [(np.float64(0.4636203362543203), 1500)],
        },
        "Q1.resonator.readout.iw3": {
            "cosine": [(np.float64(-0.8860339631252466), 1500)],
            "sine": [(np.float64(-0.4636203362543203), 1500)],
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
            "cosine": [(np.float64(0.10075500991993268), 2000)],
            "sine": [(np.float64(-0.9949112663831052), 2000)],
        },
        "Q2.resonator.readout.iw2": {
            "cosine": [(np.float64(0.9949112663831052), 2000)],
            "sine": [(np.float64(0.10075500991993268), 2000)],
        },
        "Q2.resonator.readout.iw3": {
            "cosine": [(np.float64(-0.9949112663831052), 2000)],
            "sine": [(np.float64(-0.10075500991993268), 2000)],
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
            "cosine": [(np.float64(-0.2586082206075914), 1700)],
            "sine": [(np.float64(0.9659822918843675), 1700)],
        },
        "Q3.resonator.readout.iw2": {
            "cosine": [(np.float64(-0.9659822918843675), 1700)],
            "sine": [(np.float64(-0.2586082206075914), 1700)],
        },
        "Q3.resonator.readout.iw3": {
            "cosine": [(np.float64(0.9659822918843675), 1700)],
            "sine": [(np.float64(0.2586082206075914), 1700)],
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
            "cosine": [(np.float64(-0.9992726172814222), 2000)],
            "sine": [(np.float64(0.038134450979872406), 2000)],
        },
        "Q4.resonator.readout.iw2": {
            "cosine": [(np.float64(-0.038134450979872406), 2000)],
            "sine": [(np.float64(-0.9992726172814222), 2000)],
        },
        "Q4.resonator.readout.iw3": {
            "cosine": [(np.float64(0.038134450979872406), 2000)],
            "sine": [(np.float64(0.9992726172814222), 2000)],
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
            "cosine": [(np.float64(0.8090778512272913), 2000)],
            "sine": [(np.float64(-0.5877014809011708), 2000)],
        },
        "Q5.resonator.readout.iw2": {
            "cosine": [(np.float64(0.5877014809011708), 2000)],
            "sine": [(np.float64(0.8090778512272913), 2000)],
        },
        "Q5.resonator.readout.iw3": {
            "cosine": [(np.float64(-0.5877014809011708), 2000)],
            "sine": [(np.float64(-0.8090778512272913), 2000)],
        },
        "Q5.resonator.readout_GEF.iw1": {
            "cosine": [(np.float64(0.8008315784217575), 3000)],
            "sine": [(np.float64(-0.5988896250583379), 3000)],
        },
        "Q5.resonator.readout_GEF.iw2": {
            "cosine": [(np.float64(0.5988896250583379), 3000)],
            "sine": [(np.float64(0.8008315784217575), 3000)],
        },
        "Q5.resonator.readout_GEF.iw3": {
            "cosine": [(np.float64(-0.5988896250583379), 3000)],
            "sine": [(np.float64(-0.8008315784217575), 3000)],
        },
        "Q6.resonator.readout.iw1": {
            "cosine": [(np.float64(0.14695772705876126), 2000)],
            "sine": [(np.float64(0.9891427735457216), 2000)],
        },
        "Q6.resonator.readout.iw2": {
            "cosine": [(np.float64(-0.9891427735457216), 2000)],
            "sine": [(np.float64(0.14695772705876126), 2000)],
        },
        "Q6.resonator.readout.iw3": {
            "cosine": [(np.float64(0.9891427735457216), 2000)],
            "sine": [(np.float64(-0.14695772705876126), 2000)],
        },
        "Q6.resonator.readout_GEF.iw1": {
            "cosine": [(np.float64(0.13837382762953257), 3000)],
            "sine": [(np.float64(0.9903800703907326), 3000)],
        },
        "Q6.resonator.readout_GEF.iw2": {
            "cosine": [(np.float64(-0.9903800703907326), 3000)],
            "sine": [(np.float64(0.13837382762953257), 3000)],
        },
        "Q6.resonator.readout_GEF.iw3": {
            "cosine": [(np.float64(0.9903800703907326), 3000)],
            "sine": [(np.float64(-0.13837382762953257), 3000)],
        },
        "Q6.resonator.readout_hi.iw1": {
            "cosine": [(np.float64(0.14695772705876126), 2000)],
            "sine": [(np.float64(0.9891427735457216), 2000)],
        },
        "Q6.resonator.readout_hi.iw2": {
            "cosine": [(np.float64(-0.9891427735457216), 2000)],
            "sine": [(np.float64(0.14695772705876126), 2000)],
        },
        "Q6.resonator.readout_hi.iw3": {
            "cosine": [(np.float64(0.9891427735457216), 2000)],
            "sine": [(np.float64(-0.14695772705876126), 2000)],
        },
    },
    "mixers": {},
    "oscillators": {},
}

loaded_config = None

