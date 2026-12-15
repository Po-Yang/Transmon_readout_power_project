
# Single QUA script generated at 2026-12-15 15:10:22.776235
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
    a1 = declare(fixed, value=[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.2222222222222222, 0.23539999999999997, 0.24933333333333335, 0.2641111111111111, 0.27975555555555554, 0.29633333333333334, 0.3138888888888889, 0.3324888888888889, 0.3522, 0.37306666666666666, 0.3951777777777778, 0.41857777777777777, 0.4434, 0.4696666666666667, 0.4974888888888889, 0.5269777777777778, 0.5581999999999999, 0.5912666666666666, 0.6263111111111112, 0.6555555555555556, 0.6555555555555556, 0.6555555555555556, 0.6555555555555556, 0.6555555555555556, 0.6555555555555556, 0.6555555555555556, 0.6555555555555556, 0.6555555555555556, 0.6555555555555556, 0.6555555555555556, 0.6555555555555556, 0.6555555555555556, 0.6555555555555556, 0.6555555555555556, 0.6555555555555556, 0.6555555555555556, 0.6555555555555556, 0.6555555555555556, 0.6555555555555556, 0.6555555555555556, 0.6555555555555556, 0.6555555555555556, 0.6555555555555556, 0.6555555555555556, 0.6555555555555556, 0.6555555555555556, 0.6555555555555556, 0.6555555555555556, 0.6555555555555556, 0.6555555555555556, 0.6555555555555556, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0])
    a2 = declare(int, value=[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0])
    a3 = declare(int, value=[4, 4, 500, 2500, 6250, 12500, 20000, 30000, 45000, 65000, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 750, 750, 750, 750, 750, 750, 750, 750, 750, 750, 750, 750, 750, 750, 750, 750, 750, 750, 750, 500, 500, 1500, 1500, 4250, 4250, 8500, 8500, 14000, 14000, 22500, 22500, 35000, 35000, 42500, 42500, 56250, 56250, 97500, 97500, 22500, 22500, 22500, 22500, 22500, 22500, 35000, 35000, 35000, 35000, 35000, 35000, 4, 4, 500, 2500, 6250, 12500, 20000, 30000, 45000, 65000])
    a4 = declare(int, value=[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0])
    a5 = declare(int, value=[4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 8750, 8750, 17500, 17500, 4, 4, 8750, 8750, 17500, 17500, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4])
    a6 = declare(int, value=[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0])
    a7 = declare(int, value=[0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1])
    a8 = declare(int, value=[300, 300, 250, 250, 250, 250, 250, 250, 250, 250, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 200, 200, 200, 200, 200, 200, 200, 200, 200, 200, 200, 200, 200, 200, 200, 200, 200, 200, 200, 150, 150, 150, 150, 150, 150, 150, 150, 150, 150, 150, 150, 150, 150, 150, 150, 150, 150, 150, 150, 400, 400, 400, 400, 400, 400, 400, 400, 400, 400, 400, 400, 150, 150, 250, 250, 250, 250, 250, 250, 250, 250])
    a9 = declare(int, value=[125000, 125000, 125000, 125000, 125000, 125000, 125000, 125000, 125000, 125000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 5000, 250000, 250000, 250000, 250000, 250000, 250000, 250000, 250000, 250000, 250000, 250000, 250000, 250000, 250000, 250000, 250000, 250000, 250000, 250000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 125000, 125000, 125000, 125000, 125000, 125000, 125000, 125000])
    a10 = declare(int, value=[-243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -246184553, -246034553, -245884553, -245734553, -245584553, -245434553, -245284553, -245134553, -244984553, -244834553, -244684553, -244534553, -244384553, -244234553, -244084553, -243934553, -243784553, -243634553, -243484553, -243334553, -243184553, -243034553, -242884553, -242734553, -242584553, -242434553, -242284553, -242134553, -241984553, -241834553, -241684553, -241534553, -241384553, -241234553, -241084553, -240934553, -240784553, -240634553, -240484553, -240334553, -240184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553, -243184553])
    a11 = declare(fixed, value=[1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0])
    set_dc_offset('q1.z', 'single', 1.7)
    set_dc_offset('q2.z', 'single', -1.55)
    set_dc_offset('q3.z', 'single', -0.715)
    wait(20, 'q2.z')
    align('q2.resonator', 'q2.xy', 'q2.z')
    align()
    with for_each_((v12,v2,v3,v4,v5,v6,v7,v8,v9,v10,v11),(a1,a2,a3,a4,a5,a6,a7,a8,a9,a10,a11)):
        with for_(v1,0,(v1<v8),(v1+1)):
            save(v1, r1)
            wait(v9, 'q2.xy', 'q2.resonator')
            align('q2.resonator', 'q2.xy', 'q2.z')
            with if_((v7==1)):
                play('x180', 'q2.xy')
            align('q2.resonator', 'q2.xy', 'q2.z')
            with if_((v2==1)):
                measure('readout_hi', 'q2.resonator', dual_demod.full("iw1", "iw2", v13), dual_demod.full("iw3", "iw1", v14), amplitude_scale=v12)
            wait(v3, 'q2.resonator')
            align('q2.resonator', 'q2.xy', 'q2.z')
            with if_((v4==1)):
                play('x180', 'q2.xy')
            align('q2.resonator', 'q2.xy', 'q2.z')
            wait(v5, 'q2.resonator')
            align('q2.resonator', 'q2.xy', 'q2.z')
            with if_((v6==1)):
                play('x180', 'q2.xy')
            align('q2.resonator', 'q2.xy', 'q2.z')
            update_frequency('q2.resonator', v10, 'Hz', False)
            measure('readout', 'q2.resonator', dual_demod.full("iw1", "iw2", v15), dual_demod.full("iw3", "iw1", v16), amplitude_scale=v11)
            update_frequency('q2.resonator', -243184553, 'Hz', False)
            save(v15, r2)
            save(v16, r3)
            wait(750, 'q2.resonator')
            align('q2.resonator', 'q2.xy', 'q2.z')
    with stream_processing():
        r1.save("n")
        r2.buffer(18960).save("I")
        r3.buffer(18960).save("Q")

config = {
    "controllers": {
        "con1": {
            "fems": {
                "2": {
                    "type": "LF",
                    "analog_outputs": {
                        "1": {
                            "delay": 31,
                            "shareable": False,
                            "offset": 0,
                            "sampling_rate": 2000000000.0,
                            "output_mode": "amplified",
                        },
                        "2": {
                            "delay": 31,
                            "shareable": False,
                            "offset": 0,
                            "sampling_rate": 2000000000.0,
                            "output_mode": "amplified",
                        },
                        "3": {
                            "delay": 31,
                            "shareable": False,
                            "offset": 0,
                            "sampling_rate": 2000000000.0,
                            "output_mode": "amplified",
                        },
                        "6": {
                            "delay": 35,
                            "shareable": False,
                            "crosstalk": {
                                "7": 0.0,
                                "8": 0.0,
                            },
                            "offset": 0,
                            "sampling_rate": 2000000000.0,
                            "output_mode": "amplified",
                        },
                        "7": {
                            "delay": 31,
                            "shareable": False,
                            "crosstalk": {
                                "6": 0.0,
                                "8": 0.0,
                            },
                            "offset": 0,
                            "sampling_rate": 2000000000.0,
                            "output_mode": "amplified",
                        },
                        "8": {
                            "delay": 31,
                            "shareable": False,
                            "crosstalk": {
                                "6": 0.0,
                                "7": 0.0,
                            },
                            "offset": 0,
                            "sampling_rate": 2000000000.0,
                            "output_mode": "amplified",
                        },
                    },
                },
                "7": {
                    "type": "MW",
                    "analog_outputs": {
                        "8": {
                            "band": 2,
                            "delay": 0,
                            "shareable": False,
                            "sampling_rate": 1000000000.0,
                            "full_scale_power_dbm": -11,
                            "upconverter_frequency": 5900000000,
                        },
                        "3": {
                            "band": 1,
                            "delay": 22,
                            "shareable": False,
                            "sampling_rate": 1000000000.0,
                            "full_scale_power_dbm": 7,
                            "upconverter_frequency": 4500000000.0,
                        },
                        "5": {
                            "band": 2,
                            "delay": 0,
                            "shareable": False,
                            "sampling_rate": 1000000000.0,
                            "full_scale_power_dbm": 7,
                            "upconverter_frequency": 5800000000.0,
                        },
                        "6": {
                            "band": 1,
                            "delay": 22,
                            "shareable": False,
                            "sampling_rate": 1000000000.0,
                            "full_scale_power_dbm": 7,
                            "upconverter_frequency": 3800000000.0,
                        },
                        "7": {
                            "band": 1,
                            "delay": 22,
                            "shareable": False,
                            "sampling_rate": 1000000000.0,
                            "full_scale_power_dbm": 7,
                            "upconverter_frequency": 4300000000.0,
                        },
                        "2": {
                            "band": 1,
                            "delay": 22,
                            "shareable": False,
                            "sampling_rate": 1000000000.0,
                            "full_scale_power_dbm": -5,
                            "upconverter_frequency": 4700000000.0,
                        },
                    },
                    "analog_inputs": {
                        "1": {
                            "band": 2,
                            "downconverter_frequency": 5900000000,
                            "sampling_rate": 1000000000.0,
                            "shareable": False,
                            "gain_db": 10,
                        },
                    },
                },
            },
        },
    },
    "elements": {
        "q1.xy": {
            "operations": {
                "x180_DragCosine": "q1.xy.x180_DragCosine.pulse",
                "x90_DragCosine": "q1.xy.x90_DragCosine.pulse",
                "-x90_DragCosine": "q1.xy.-x90_DragCosine.pulse",
                "y180_DragCosine": "q1.xy.y180_DragCosine.pulse",
                "y90_DragCosine": "q1.xy.y90_DragCosine.pulse",
                "-y90_DragCosine": "q1.xy.-y90_DragCosine.pulse",
                "x180": "q1.xy.x180_DragCosine.pulse",
                "x90": "q1.xy.x90_DragCosine.pulse",
                "-x90": "q1.xy.-x90_DragCosine.pulse",
                "y180": "q1.xy.y180_DragCosine.pulse",
                "y90": "q1.xy.y90_DragCosine.pulse",
                "-y90": "q1.xy.-y90_DragCosine.pulse",
                "saturation": "q1.xy.saturation.pulse",
            },
            "intermediate_frequency": 152128521.93922234,
            "MWInput": {
                "port": ('con1', 7, 3),
                "upconverter": 1,
            },
        },
        "q1.resonator": {
            "operations": {
                "readout": "q1.resonator.readout.pulse",
                "const": "q1.resonator.const.pulse",
            },
            "intermediate_frequency": -378052924.0,
            "MWOutput": {
                "port": ('con1', 7, 1),
            },
            "smearing": 0,
            "time_of_flight": 1000,
            "MWInput": {
                "port": ('con1', 7, 8),
                "upconverter": 1,
            },
        },
        "q1.z": {
            "operations": {
                "const": "q1.z.const.pulse",
                "z0": "q1.z.z0.pulse",
                "z90": "q1.z.z90.pulse",
                "z180": "q1.z.z180.pulse",
                "-z90": "q1.z.-z90.pulse",
            },
            "singleInput": {
                "port": ('con1', 2, 6),
            },
        },
        "q2.xy": {
            "operations": {
                "x180_DragCosine": "q2.xy.x180_DragCosine.pulse",
                "x90_DragCosine": "q2.xy.x90_DragCosine.pulse",
                "-x90_DragCosine": "q2.xy.-x90_DragCosine.pulse",
                "y180_DragCosine": "q2.xy.y180_DragCosine.pulse",
                "y90_DragCosine": "q2.xy.y90_DragCosine.pulse",
                "-y90_DragCosine": "q2.xy.-y90_DragCosine.pulse",
                "x180": "q2.xy.x180_DragCosine.pulse",
                "x90": "q2.xy.x90_DragCosine.pulse",
                "-x90": "q2.xy.-x90_DragCosine.pulse",
                "y180": "q2.xy.y180_DragCosine.pulse",
                "y90": "q2.xy.y90_DragCosine.pulse",
                "-y90": "q2.xy.-y90_DragCosine.pulse",
                "saturation": "q2.xy.saturation.pulse",
            },
            "intermediate_frequency": -168004997.8234167,
            "core": "q2",
            "MWInput": {
                "port": ('con1', 7, 2),
                "upconverter": 1,
            },
        },
        "q2.resonator": {
            "operations": {
                "readout": "q2.resonator.readout.pulse",
                "const": "q2.resonator.const.pulse",
                "readout_hi": "q2.resonator.readout_hi.pulse",
            },
            "intermediate_frequency": -243184553.0,
            "core": "q2",
            "MWOutput": {
                "port": ('con1', 7, 1),
            },
            "smearing": 0,
            "time_of_flight": 1000,
            "MWInput": {
                "port": ('con1', 7, 8),
                "upconverter": 1,
            },
        },
        "q2.z": {
            "operations": {
                "const": "q2.z.const.pulse",
                "z0": "q2.z.z0.pulse",
                "z90": "q2.z.z90.pulse",
                "z180": "q2.z.z180.pulse",
                "-z90": "q2.z.-z90.pulse",
            },
            "singleInput": {
                "port": ('con1', 2, 7),
            },
        },
        "q3.xy": {
            "operations": {
                "x180_DragCosine": "q3.xy.x180_DragCosine.pulse",
                "x90_DragCosine": "q3.xy.x90_DragCosine.pulse",
                "-x90_DragCosine": "q3.xy.-x90_DragCosine.pulse",
                "y180_DragCosine": "q3.xy.y180_DragCosine.pulse",
                "y90_DragCosine": "q3.xy.y90_DragCosine.pulse",
                "-y90_DragCosine": "q3.xy.-y90_DragCosine.pulse",
                "x180": "q3.xy.x180_DragCosine.pulse",
                "x90": "q3.xy.x90_DragCosine.pulse",
                "-x90": "q3.xy.-x90_DragCosine.pulse",
                "y180": "q3.xy.y180_DragCosine.pulse",
                "y90": "q3.xy.y90_DragCosine.pulse",
                "-y90": "q3.xy.-y90_DragCosine.pulse",
                "saturation": "q3.xy.saturation.pulse",
            },
            "intermediate_frequency": 194080084.69291687,
            "MWInput": {
                "port": ('con1', 7, 5),
                "upconverter": 1,
            },
        },
        "q3.resonator": {
            "operations": {
                "readout": "q3.resonator.readout.pulse",
                "const": "q3.resonator.const.pulse",
            },
            "intermediate_frequency": -378335380.0,
            "MWOutput": {
                "port": ('con1', 7, 1),
            },
            "smearing": 0,
            "time_of_flight": 1000,
            "MWInput": {
                "port": ('con1', 7, 8),
                "upconverter": 1,
            },
        },
        "q3.z": {
            "operations": {
                "const": "q3.z.const.pulse",
                "z0": "q3.z.z0.pulse",
                "z90": "q3.z.z90.pulse",
                "z180": "q3.z.z180.pulse",
                "-z90": "q3.z.-z90.pulse",
            },
            "singleInput": {
                "port": ('con1', 2, 8),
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
        "q1.xy.x180_DragCosine.pulse": {
            "operation": "control",
            "length": 32,
            "waveforms": {
                "I": "q1.xy.x180_DragCosine.wf.I",
                "Q": "q1.xy.x180_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "q1.xy.x90_DragCosine.pulse": {
            "operation": "control",
            "length": 32,
            "waveforms": {
                "I": "q1.xy.x90_DragCosine.wf.I",
                "Q": "q1.xy.x90_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "q1.xy.-x90_DragCosine.pulse": {
            "operation": "control",
            "length": 32,
            "waveforms": {
                "I": "q1.xy.-x90_DragCosine.wf.I",
                "Q": "q1.xy.-x90_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "q1.xy.y180_DragCosine.pulse": {
            "operation": "control",
            "length": 32,
            "waveforms": {
                "I": "q1.xy.y180_DragCosine.wf.I",
                "Q": "q1.xy.y180_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "q1.xy.y90_DragCosine.pulse": {
            "operation": "control",
            "length": 32,
            "waveforms": {
                "I": "q1.xy.y90_DragCosine.wf.I",
                "Q": "q1.xy.y90_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "q1.xy.-y90_DragCosine.pulse": {
            "operation": "control",
            "length": 32,
            "waveforms": {
                "I": "q1.xy.-y90_DragCosine.wf.I",
                "Q": "q1.xy.-y90_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "q1.xy.saturation.pulse": {
            "operation": "control",
            "length": 20000,
            "waveforms": {
                "I": "q1.xy.saturation.wf.I",
                "Q": "q1.xy.saturation.wf.Q",
            },
            "digital_marker": "ON",
        },
        "q1.resonator.readout.pulse": {
            "operation": "measurement",
            "length": 8000,
            "waveforms": {
                "I": "q1.resonator.readout.wf.I",
                "Q": "q1.resonator.readout.wf.Q",
            },
            "digital_marker": "ON",
            "integration_weights": {
                "iw1": "q1.resonator.readout.iw1",
                "iw2": "q1.resonator.readout.iw2",
                "iw3": "q1.resonator.readout.iw3",
            },
        },
        "q1.resonator.const.pulse": {
            "operation": "control",
            "length": 100,
            "waveforms": {
                "I": "q1.resonator.const.wf.I",
                "Q": "q1.resonator.const.wf.Q",
            },
        },
        "q1.z.const.pulse": {
            "operation": "control",
            "length": 100,
            "waveforms": {
                "single": "q1.z.const.wf",
            },
        },
        "q1.z.z0.pulse": {
            "operation": "control",
            "length": 32,
            "waveforms": {
                "single": "q1.z.z0.wf",
            },
        },
        "q1.z.z90.pulse": {
            "operation": "control",
            "length": 32,
            "waveforms": {
                "single": "q1.z.z90.wf",
            },
        },
        "q1.z.z180.pulse": {
            "operation": "control",
            "length": 32,
            "waveforms": {
                "single": "q1.z.z180.wf",
            },
        },
        "q1.z.-z90.pulse": {
            "operation": "control",
            "length": 32,
            "waveforms": {
                "single": "q1.z.-z90.wf",
            },
        },
        "q2.xy.x180_DragCosine.pulse": {
            "operation": "control",
            "length": 32,
            "waveforms": {
                "I": "q2.xy.x180_DragCosine.wf.I",
                "Q": "q2.xy.x180_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "q2.xy.x90_DragCosine.pulse": {
            "operation": "control",
            "length": 32,
            "waveforms": {
                "I": "q2.xy.x90_DragCosine.wf.I",
                "Q": "q2.xy.x90_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "q2.xy.-x90_DragCosine.pulse": {
            "operation": "control",
            "length": 32,
            "waveforms": {
                "I": "q2.xy.-x90_DragCosine.wf.I",
                "Q": "q2.xy.-x90_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "q2.xy.y180_DragCosine.pulse": {
            "operation": "control",
            "length": 32,
            "waveforms": {
                "I": "q2.xy.y180_DragCosine.wf.I",
                "Q": "q2.xy.y180_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "q2.xy.y90_DragCosine.pulse": {
            "operation": "control",
            "length": 32,
            "waveforms": {
                "I": "q2.xy.y90_DragCosine.wf.I",
                "Q": "q2.xy.y90_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "q2.xy.-y90_DragCosine.pulse": {
            "operation": "control",
            "length": 32,
            "waveforms": {
                "I": "q2.xy.-y90_DragCosine.wf.I",
                "Q": "q2.xy.-y90_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "q2.xy.saturation.pulse": {
            "operation": "control",
            "length": 20000,
            "waveforms": {
                "I": "q2.xy.saturation.wf.I",
                "Q": "q2.xy.saturation.wf.Q",
            },
            "digital_marker": "ON",
        },
        "q2.resonator.readout.pulse": {
            "operation": "measurement",
            "length": 8000,
            "waveforms": {
                "I": "q2.resonator.readout.wf.I",
                "Q": "q2.resonator.readout.wf.Q",
            },
            "digital_marker": "ON",
            "integration_weights": {
                "iw1": "q2.resonator.readout.iw1",
                "iw2": "q2.resonator.readout.iw2",
                "iw3": "q2.resonator.readout.iw3",
            },
        },
        "q2.resonator.const.pulse": {
            "operation": "control",
            "length": 100,
            "waveforms": {
                "I": "q2.resonator.const.wf.I",
                "Q": "q2.resonator.const.wf.Q",
            },
        },
        "q2.resonator.readout_hi.pulse": {
            "operation": "measurement",
            "length": 2000,
            "waveforms": {
                "I": "q2.resonator.readout_hi.wf.I",
                "Q": "q2.resonator.readout_hi.wf.Q",
            },
            "digital_marker": "ON",
            "integration_weights": {
                "iw1": "q2.resonator.readout_hi.iw1",
                "iw2": "q2.resonator.readout_hi.iw2",
                "iw3": "q2.resonator.readout_hi.iw3",
            },
        },
        "q2.z.const.pulse": {
            "operation": "control",
            "length": 100,
            "waveforms": {
                "single": "q2.z.const.wf",
            },
        },
        "q2.z.z0.pulse": {
            "operation": "control",
            "length": 32,
            "waveforms": {
                "single": "q2.z.z0.wf",
            },
        },
        "q2.z.z90.pulse": {
            "operation": "control",
            "length": 32,
            "waveforms": {
                "single": "q2.z.z90.wf",
            },
        },
        "q2.z.z180.pulse": {
            "operation": "control",
            "length": 32,
            "waveforms": {
                "single": "q2.z.z180.wf",
            },
        },
        "q2.z.-z90.pulse": {
            "operation": "control",
            "length": 32,
            "waveforms": {
                "single": "q2.z.-z90.wf",
            },
        },
        "q3.xy.x180_DragCosine.pulse": {
            "operation": "control",
            "length": 100,
            "waveforms": {
                "I": "q3.xy.x180_DragCosine.wf.I",
                "Q": "q3.xy.x180_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "q3.xy.x90_DragCosine.pulse": {
            "operation": "control",
            "length": 100,
            "waveforms": {
                "I": "q3.xy.x90_DragCosine.wf.I",
                "Q": "q3.xy.x90_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "q3.xy.-x90_DragCosine.pulse": {
            "operation": "control",
            "length": 100,
            "waveforms": {
                "I": "q3.xy.-x90_DragCosine.wf.I",
                "Q": "q3.xy.-x90_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "q3.xy.y180_DragCosine.pulse": {
            "operation": "control",
            "length": 100,
            "waveforms": {
                "I": "q3.xy.y180_DragCosine.wf.I",
                "Q": "q3.xy.y180_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "q3.xy.y90_DragCosine.pulse": {
            "operation": "control",
            "length": 100,
            "waveforms": {
                "I": "q3.xy.y90_DragCosine.wf.I",
                "Q": "q3.xy.y90_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "q3.xy.-y90_DragCosine.pulse": {
            "operation": "control",
            "length": 100,
            "waveforms": {
                "I": "q3.xy.-y90_DragCosine.wf.I",
                "Q": "q3.xy.-y90_DragCosine.wf.Q",
            },
            "digital_marker": "ON",
        },
        "q3.xy.saturation.pulse": {
            "operation": "control",
            "length": 20000,
            "waveforms": {
                "I": "q3.xy.saturation.wf.I",
                "Q": "q3.xy.saturation.wf.Q",
            },
            "digital_marker": "ON",
        },
        "q3.resonator.readout.pulse": {
            "operation": "measurement",
            "length": 5000,
            "waveforms": {
                "I": "q3.resonator.readout.wf.I",
                "Q": "q3.resonator.readout.wf.Q",
            },
            "digital_marker": "ON",
            "integration_weights": {
                "iw1": "q3.resonator.readout.iw1",
                "iw2": "q3.resonator.readout.iw2",
                "iw3": "q3.resonator.readout.iw3",
            },
        },
        "q3.resonator.const.pulse": {
            "operation": "control",
            "length": 100,
            "waveforms": {
                "I": "q3.resonator.const.wf.I",
                "Q": "q3.resonator.const.wf.Q",
            },
        },
        "q3.z.const.pulse": {
            "operation": "control",
            "length": 100,
            "waveforms": {
                "single": "q3.z.const.wf",
            },
        },
        "q3.z.z0.pulse": {
            "operation": "control",
            "length": 32,
            "waveforms": {
                "single": "q3.z.z0.wf",
            },
        },
        "q3.z.z90.pulse": {
            "operation": "control",
            "length": 32,
            "waveforms": {
                "single": "q3.z.z90.wf",
            },
        },
        "q3.z.z180.pulse": {
            "operation": "control",
            "length": 32,
            "waveforms": {
                "single": "q3.z.z180.wf",
            },
        },
        "q3.z.-z90.pulse": {
            "operation": "control",
            "length": 32,
            "waveforms": {
                "single": "q3.z.-z90.wf",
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
        "q1.xy.x180_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.004661307454099471), np.float64(0.018454390767225767), np.float64(0.04081454596114895), np.float64(0.07082632375585145), np.float64(0.1072610091093323), np.float64(0.14862692621240753), np.float64(0.19323050939151887), np.float64(0.2392456396035697), np.float64(0.2847884078039073), np.float64(0.3279942442863867), np.float64(0.3670942562293817), np.float64(0.4004876480994102), np.float64(0.42680725993744223), np.float64(0.44497554031605546), np.float64(0.45424866237258715), np.float64(0.45424697676100984), np.float64(0.4449705547489304), np.float64(0.426799185114002), np.float64(0.4004768249744204), np.float64(0.3670811411627334), np.float64(0.32797938916285746), np.float64(0.28477243598598995), np.float64(0.2392292187613458), np.float64(0.19321432238946387), np.float64(0.1486116413178464), np.float64(0.10724725081734017), np.float64(0.07081464549938865), np.float64(0.040805405894219764), np.float64(0.01844813167633811), np.float64(0.004658141674972213), np.float64(-3.8116936204956985e-21)],
        },
        "q1.xy.x180_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0008035831253030797), np.float64(0.001570776939360644), np.float64(0.002266776857398231), np.float64(0.002859878981590198), np.float64(0.003322861503981486), np.float64(0.003634171580862774), np.float64(0.0037788661232628726), np.float64(0.0037492655959307964), np.float64(0.0035452923375645313), np.float64(0.0031744785721440146), np.float64(0.0026516435855664746), np.float64(0.00199825387574803), np.float64(0.001241493828786698), np.float64(0.0004130870346465609), np.float64(-0.00045208081018098626), np.float64(-0.0013174778275949115), np.float64(-0.0021465150576792597), np.float64(-0.0029041398482463885), np.float64(-0.0035583643934287783), np.float64(-0.004081663015639627), np.float64(-0.0044521773955862), np.float64(-0.004654677201347166), np.float64(-0.004681234096501363), np.float64(-0.004531579466778804), np.float64(-0.004213129863100549), np.float64(-0.0037406785279459824), np.float64(-0.0031357658321287327), np.float64(-0.002425755375950352), np.float64(-0.0016426553001725943), np.float64(-0.0008217354542690098), np.float64(-9.784626008249204e-19)],
        },
        "q1.xy.x90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0023236924187316336), np.float64(0.009199635153952338), np.float64(0.02034631955900839), np.float64(0.035307388147795875), np.float64(0.053470318391819475), np.float64(0.07409150009090719), np.float64(0.09632667961986412), np.float64(0.11926552462710652), np.float64(0.14196889406524663), np.float64(0.16350728767431869), np.float64(0.18299890075046293), np.float64(0.1996457261933709), np.float64(0.2127662257729915), np.float64(0.22182323301675214), np.float64(0.22644594534219314), np.float64(0.22644510505373724), np.float64(0.2218207476787551), np.float64(0.21276220042040633), np.float64(0.1996403307943904), np.float64(0.18299236280349376), np.float64(0.16349988229755175), np.float64(0.1419609320089838), np.float64(0.11925733872927406), np.float64(0.0963186102928936), np.float64(0.07408388047045467), np.float64(0.05346345979278656), np.float64(0.0353015664601527), np.float64(0.020341763175538898), np.float64(0.00919651495598492), np.float64(0.0023221142570184605), np.float64(-1.9001543356004033e-21)],
        },
        "q1.xy.x90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0004005914723443581), np.float64(0.0007830426337358948), np.float64(0.001130003169788805), np.float64(0.0014256684789514585), np.float64(0.001656468310947035), np.float64(0.0018116584314544506), np.float64(0.001883789612355477), np.float64(0.001869033554826701), np.float64(0.0017673515441983662), np.float64(0.0015824984436565454), np.float64(0.0013218617646729674), np.float64(0.0009961426976229904), np.float64(0.000618892837741614), np.float64(0.00020592660324097586), np.float64(-0.00022536525676883517), np.float64(-0.0006567713608199999), np.float64(-0.001070051871784588), np.float64(-0.001447732812040028), np.float64(-0.0017738680500088277), np.float64(-0.0020347358544044888), np.float64(-0.0022194397093187822), np.float64(-0.002320387194133918), np.float64(-0.0023336259810070275), np.float64(-0.0022590221639581087), np.float64(-0.002100272942392715), np.float64(-0.001864752844967518), np.float64(-0.0015631998881830754), np.float64(-0.0012092550067333643), np.float64(-0.0008188744692743753), np.float64(-0.00040964052770399933), np.float64(-4.877700409033747e-19)],
        },
        "q1.xy.-x90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.0023236924187316336), np.float64(-0.009199635153952338), np.float64(-0.02034631955900839), np.float64(-0.035307388147795875), np.float64(-0.053470318391819475), np.float64(-0.07409150009090719), np.float64(-0.09632667961986412), np.float64(-0.11926552462710652), np.float64(-0.14196889406524663), np.float64(-0.16350728767431869), np.float64(-0.18299890075046293), np.float64(-0.1996457261933709), np.float64(-0.2127662257729915), np.float64(-0.22182323301675214), np.float64(-0.22644594534219314), np.float64(-0.22644510505373724), np.float64(-0.2218207476787551), np.float64(-0.21276220042040633), np.float64(-0.1996403307943904), np.float64(-0.18299236280349376), np.float64(-0.16349988229755175), np.float64(-0.1419609320089838), np.float64(-0.11925733872927406), np.float64(-0.0963186102928936), np.float64(-0.07408388047045467), np.float64(-0.05346345979278656), np.float64(-0.0353015664601527), np.float64(-0.020341763175538898), np.float64(-0.00919651495598492), np.float64(-0.0023221142570184605), np.float64(1.900154335600463e-21)],
        },
        "q1.xy.-x90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.00040059147234435785), np.float64(-0.0007830426337358937), np.float64(-0.0011300031697888027), np.float64(-0.0014256684789514542), np.float64(-0.0016564683109470285), np.float64(-0.0018116584314544415), np.float64(-0.0018837896123554652), np.float64(-0.0018690335548266865), np.float64(-0.0017673515441983488), np.float64(-0.0015824984436565255), np.float64(-0.001321861764672945), np.float64(-0.000996142697622966), np.float64(-0.000618892837741588), np.float64(-0.0002059266032409487), np.float64(0.0002253652567688629), np.float64(0.0006567713608200276), np.float64(0.001070051871784615), np.float64(0.001447732812040054), np.float64(0.0017738680500088522), np.float64(0.0020347358544045113), np.float64(0.002219439709318802), np.float64(0.002320387194133935), np.float64(0.0023336259810070423), np.float64(0.0022590221639581204), np.float64(0.002100272942392724), np.float64(0.0018647528449675245), np.float64(0.0015631998881830797), np.float64(0.0012092550067333667), np.float64(0.0008188744692743763), np.float64(0.0004096405277039996), np.float64(4.877700409033747e-19)],
        },
        "q1.xy.y180_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.0008035831253030794), np.float64(-0.001570776939360643), np.float64(-0.0022667768573982282), np.float64(-0.002859878981590194), np.float64(-0.0033228615039814797), np.float64(-0.003634171580862765), np.float64(-0.003778866123262861), np.float64(-0.0037492655959307816), np.float64(-0.003545292337564514), np.float64(-0.0031744785721439946), np.float64(-0.002651643585566452), np.float64(-0.001998253875748005), np.float64(-0.0012414938287866719), np.float64(-0.00041308703464653366), np.float64(0.00045208081018101407), np.float64(0.0013174778275949393), np.float64(0.002146515057679287), np.float64(0.0029041398482464145), np.float64(0.003558364393428803), np.float64(0.004081663015639649), np.float64(0.00445217739558622), np.float64(0.004654677201347183), np.float64(0.0046812340965013775), np.float64(0.004531579466778816), np.float64(0.0042131298631005575), np.float64(0.003740678527945989), np.float64(0.003135765832128737), np.float64(0.0024257553759503545), np.float64(0.0016426553001725954), np.float64(0.0008217354542690101), np.float64(9.784626008249204e-19)],
        },
        "q1.xy.y180_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.004661307454099471), np.float64(0.018454390767225767), np.float64(0.04081454596114895), np.float64(0.07082632375585145), np.float64(0.1072610091093323), np.float64(0.14862692621240753), np.float64(0.19323050939151887), np.float64(0.2392456396035697), np.float64(0.2847884078039073), np.float64(0.3279942442863867), np.float64(0.3670942562293817), np.float64(0.4004876480994102), np.float64(0.42680725993744223), np.float64(0.44497554031605546), np.float64(0.45424866237258715), np.float64(0.45424697676100984), np.float64(0.4449705547489304), np.float64(0.426799185114002), np.float64(0.4004768249744204), np.float64(0.3670811411627334), np.float64(0.32797938916285746), np.float64(0.28477243598598995), np.float64(0.2392292187613458), np.float64(0.19321432238946387), np.float64(0.1486116413178464), np.float64(0.10724725081734017), np.float64(0.07081464549938865), np.float64(0.040805405894219764), np.float64(0.01844813167633811), np.float64(0.004658141674972213), np.float64(-3.811693620495759e-21)],
        },
        "q1.xy.y90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.00040059147234435796), np.float64(-0.0007830426337358942), np.float64(-0.0011300031697888038), np.float64(-0.0014256684789514563), np.float64(-0.0016564683109470317), np.float64(-0.001811658431454446), np.float64(-0.001883789612355471), np.float64(-0.0018690335548266937), np.float64(-0.0017673515441983575), np.float64(-0.0015824984436565354), np.float64(-0.0013218617646729562), np.float64(-0.0009961426976229783), np.float64(-0.000618892837741601), np.float64(-0.00020592660324096228), np.float64(0.00022536525676884904), np.float64(0.0006567713608200137), np.float64(0.0010700518717846016), np.float64(0.001447732812040041), np.float64(0.0017738680500088398), np.float64(0.0020347358544045), np.float64(0.002219439709318792), np.float64(0.0023203871941339265), np.float64(0.002333625981007035), np.float64(0.0022590221639581147), np.float64(0.0021002729423927192), np.float64(0.0018647528449675212), np.float64(0.0015631998881830776), np.float64(0.0012092550067333656), np.float64(0.0008188744692743758), np.float64(0.0004096405277039995), np.float64(4.877700409033747e-19)],
        },
        "q1.xy.y90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0023236924187316336), np.float64(0.009199635153952338), np.float64(0.02034631955900839), np.float64(0.035307388147795875), np.float64(0.053470318391819475), np.float64(0.07409150009090719), np.float64(0.09632667961986412), np.float64(0.11926552462710652), np.float64(0.14196889406524663), np.float64(0.16350728767431869), np.float64(0.18299890075046293), np.float64(0.1996457261933709), np.float64(0.2127662257729915), np.float64(0.22182323301675214), np.float64(0.22644594534219314), np.float64(0.22644510505373724), np.float64(0.2218207476787551), np.float64(0.21276220042040633), np.float64(0.1996403307943904), np.float64(0.18299236280349376), np.float64(0.16349988229755175), np.float64(0.1419609320089838), np.float64(0.11925733872927406), np.float64(0.0963186102928936), np.float64(0.07408388047045467), np.float64(0.05346345979278656), np.float64(0.0353015664601527), np.float64(0.020341763175538898), np.float64(0.00919651495598492), np.float64(0.0023221142570184605), np.float64(-1.900154335600433e-21)],
        },
        "q1.xy.-y90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0004005914723443583), np.float64(0.0007830426337358953), np.float64(0.0011300031697888064), np.float64(0.0014256684789514607), np.float64(0.0016564683109470382), np.float64(0.0018116584314544551), np.float64(0.0018837896123554828), np.float64(0.0018690335548267084), np.float64(0.0017673515441983749), np.float64(0.0015824984436565554), np.float64(0.0013218617646729787), np.float64(0.0009961426976230025), np.float64(0.0006188928377416271), np.float64(0.00020592660324098943), np.float64(-0.0002253652567688213), np.float64(-0.000656771360819986), np.float64(-0.0010700518717845742), np.float64(-0.001447732812040015), np.float64(-0.0017738680500088155), np.float64(-0.0020347358544044775), np.float64(-0.0022194397093187723), np.float64(-0.002320387194133909), np.float64(-0.00233362598100702), np.float64(-0.0022590221639581026), np.float64(-0.0021002729423927106), np.float64(-0.0018647528449675147), np.float64(-0.0015631998881830732), np.float64(-0.001209255006733363), np.float64(-0.0008188744692743747), np.float64(-0.00040964052770399917), np.float64(-4.877700409033747e-19)],
        },
        "q1.xy.-y90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.0023236924187316336), np.float64(-0.009199635153952338), np.float64(-0.02034631955900839), np.float64(-0.035307388147795875), np.float64(-0.053470318391819475), np.float64(-0.07409150009090719), np.float64(-0.09632667961986412), np.float64(-0.11926552462710652), np.float64(-0.14196889406524663), np.float64(-0.16350728767431869), np.float64(-0.18299890075046293), np.float64(-0.1996457261933709), np.float64(-0.2127662257729915), np.float64(-0.22182323301675214), np.float64(-0.22644594534219314), np.float64(-0.22644510505373724), np.float64(-0.2218207476787551), np.float64(-0.21276220042040633), np.float64(-0.1996403307943904), np.float64(-0.18299236280349376), np.float64(-0.16349988229755175), np.float64(-0.1419609320089838), np.float64(-0.11925733872927406), np.float64(-0.0963186102928936), np.float64(-0.07408388047045467), np.float64(-0.05346345979278656), np.float64(-0.0353015664601527), np.float64(-0.020341763175538898), np.float64(-0.00919651495598492), np.float64(-0.0023221142570184605), np.float64(1.9001543356003736e-21)],
        },
        "q1.xy.saturation.wf.I": {
            "type": "constant",
            "sample": 0.1,
        },
        "q1.xy.saturation.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "q1.resonator.readout.wf.I": {
            "type": "constant",
            "sample": 0.1,
        },
        "q1.resonator.readout.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "q1.resonator.const.wf.I": {
            "type": "constant",
            "sample": 0.125,
        },
        "q1.resonator.const.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "q1.z.const.wf": {
            "type": "constant",
            "sample": 1.0,
        },
        "q1.z.z0.wf": {
            "type": "constant",
            "sample": 1.0,
        },
        "q1.z.z90.wf": {
            "type": "constant",
            "sample": 0.022726030761478534,
        },
        "q1.z.z180.wf": {
            "type": "constant",
            "sample": 0.032139460921791096,
        },
        "q1.z.-z90.wf": {
            "type": "constant",
            "sample": 0.03936263993325404,
        },
        "q2.xy.x180_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.008178698181705484), np.float64(0.03237995586230668), np.float64(0.07161297070883273), np.float64(0.12427153848378329), np.float64(0.18819981123533305), np.float64(0.26078055796578026), np.float64(0.3390423143761049), np.float64(0.4197810349635023), np.float64(0.4996912670207274), np.float64(0.5755014762583043), np.float64(0.6441079838027245), np.float64(0.7027020311741977), np.float64(0.7488847711888273), np.float64(0.7807654770441729)] + [0.7970389488966926] * 2 + [np.float64(0.7807654770441729), np.float64(0.7488847711888273), np.float64(0.7027020311741978), np.float64(0.6441079838027246), np.float64(0.5755014762583042), np.float64(0.4996912670207278), np.float64(0.41978103496350266), np.float64(0.3390423143761049), np.float64(0.26078055796578026), np.float64(0.18819981123533305), np.float64(0.12427153848378335), np.float64(0.07161297070883273), np.float64(0.03237995586230668), np.float64(0.008178698181705574), np.float64(0.0)],
        },
        "q2.xy.x180_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.006675813104356202), np.float64(-0.013078317635845327), np.float64(-0.018945394306685872), np.float64(-0.024036844308621384), np.float64(-0.028144223080352648), np.float64(-0.031099374052368473), np.float64(-0.03278131299665904), np.float64(-0.03312118113522565), np.float64(-0.03210506422654258), np.float64(-0.02977456221623998), np.float64(-0.026225086130442016), np.float64(-0.021601951937146955), np.float64(-0.01609443129342352), np.float64(-0.009928002741531947), np.float64(-0.0033551205909112787), np.float64(0.003355120590911256), np.float64(0.009928002741531952), np.float64(0.01609443129342351), np.float64(0.021601951937146945), np.float64(0.02622508613044201), np.float64(0.02977456221623999), np.float64(0.03210506422654257), np.float64(0.03312118113522565), np.float64(0.03278131299665904), np.float64(0.031099374052368473), np.float64(0.028144223080352648), np.float64(0.024036844308621384), np.float64(0.018945394306685875), np.float64(0.013078317635845334), np.float64(0.006675813104356237), np.float64(8.122775215987629e-18)],
        },
        "q2.xy.x90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.004078636570653104), np.float64(0.016147532707192172), np.float64(0.03571248665026998), np.float64(0.061972345309746164), np.float64(0.09385181032890981), np.float64(0.13004546999060232), np.float64(0.1690712539116968), np.float64(0.20933112162135017), np.float64(0.24917649990092675), np.float64(0.2869757893092597), np.float64(0.32118117558861325), np.float64(0.3503920101137825), np.float64(0.37341216404339866), np.float64(0.38929900760537894), np.float64(0.3974020088923109), np.float64(0.39738937161405635), np.float64(0.38926162104758816), np.float64(0.3733515818814123), np.float64(0.35031074888827024), np.float64(0.3210826085568471), np.float64(0.28686400415425145), np.float64(0.2490561262953801), np.float64(0.2092071359142363), np.float64(0.16894876917004867), np.float64(0.12992952024718216), np.float64(0.09374713813167605), np.float64(0.061883201531166276), np.float64(0.035642450999235464), np.float64(0.01609936251524915), np.float64(0.0040541502340788035), np.float64(-2.9652770562855464e-20)],
        },
        "q2.xy.x90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.0031269830043551767), np.float64(-0.006119839081592093), np.float64(-0.008850098650121214), np.float64(-0.011200368402473907), np.float64(-0.013069283439476567), np.float64(-0.01437578388900896), np.float64(-0.015062535734769995), np.float64(-0.015098351619852589), np.float64(-0.014479509505727328), np.float64(-0.013229913487125685), np.float64(-0.011400089833712171), np.float64(-0.009065060397651132), np.float64(-0.006321182826748267), np.float64(-0.0032820905644236923), np.float64(-7.39035668787598e-05), np.float64(0.003170088573998064), np.float64(0.006315047142328346), np.float64(0.00923027164011661), np.float64(0.011794714279261025), np.float64(0.013902089160654992), np.float64(0.015465360685707799), np.float64(0.01642042183205863), np.float64(0.01672880699427036), np.float64(0.016379324710142435), np.float64(0.015388541056163177), np.float64(0.013800092889378954), np.float64(0.011682859401474273), np.float64(0.009128068559650905), np.float64(0.006245459912369425), np.float64(0.003158665044684904), np.float64(3.805878644356513e-18)],
        },
        "q2.xy.-x90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.004078636570653104), np.float64(-0.016147532707192172), np.float64(-0.03571248665026998), np.float64(-0.061972345309746164), np.float64(-0.09385181032890981), np.float64(-0.13004546999060232), np.float64(-0.1690712539116968), np.float64(-0.20933112162135017), np.float64(-0.24917649990092675), np.float64(-0.2869757893092597), np.float64(-0.32118117558861325), np.float64(-0.3503920101137825), np.float64(-0.37341216404339866), np.float64(-0.38929900760537894), np.float64(-0.3974020088923109), np.float64(-0.39738937161405635), np.float64(-0.38926162104758816), np.float64(-0.3733515818814123), np.float64(-0.35031074888827024), np.float64(-0.3210826085568471), np.float64(-0.28686400415425145), np.float64(-0.2490561262953801), np.float64(-0.2092071359142363), np.float64(-0.16894876917004867), np.float64(-0.12992952024718216), np.float64(-0.09374713813167605), np.float64(-0.061883201531166276), np.float64(-0.035642450999235464), np.float64(-0.01609936251524915), np.float64(-0.0040541502340788035), np.float64(2.9652770562855e-20)],
        },
        "q2.xy.-x90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.003126983004355177), np.float64(0.006119839081592094), np.float64(0.00885009865012122), np.float64(0.011200368402473914), np.float64(0.01306928343947658), np.float64(0.014375783889008975), np.float64(0.015062535734770016), np.float64(0.015098351619852615), np.float64(0.014479509505727359), np.float64(0.01322991348712572), np.float64(0.01140008983371221), np.float64(0.009065060397651176), np.float64(0.006321182826748313), np.float64(0.00328209056442374), np.float64(7.390356687880846e-05), np.float64(-0.0031700885739980155), np.float64(-0.006315047142328298), np.float64(-0.009230271640116566), np.float64(-0.011794714279260982), np.float64(-0.013902089160654952), np.float64(-0.015465360685707764), np.float64(-0.0164204218320586), np.float64(-0.016728806994270335), np.float64(-0.016379324710142414), np.float64(-0.015388541056163161), np.float64(-0.013800092889378942), np.float64(-0.011682859401474266), np.float64(-0.0091280685596509), np.float64(-0.006245459912369423), np.float64(-0.0031586650446849035), np.float64(-3.805878644356513e-18)],
        },
        "q2.xy.y180_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0066758131043562026), np.float64(0.013078317635845329), np.float64(0.018945394306685875), np.float64(0.02403684430862139), np.float64(0.028144223080352658), np.float64(0.03109937405236849), np.float64(0.03278131299665906), np.float64(0.03312118113522568), np.float64(0.03210506422654261), np.float64(0.029774562216240016), np.float64(0.026225086130442055), np.float64(0.021601951937146997), np.float64(0.016094431293423566), np.float64(0.009928002741531996), np.float64(0.0033551205909113277), np.float64(-0.003355120590911207), np.float64(-0.009928002741531904), np.float64(-0.016094431293423465), np.float64(-0.021601951937146903), np.float64(-0.02622508613044197), np.float64(-0.029774562216239954), np.float64(-0.032105064226542544), np.float64(-0.03312118113522562), np.float64(-0.03278131299665902), np.float64(-0.031099374052368456), np.float64(-0.028144223080352637), np.float64(-0.024036844308621377), np.float64(-0.018945394306685872), np.float64(-0.013078317635845332), np.float64(-0.006675813104356236), np.float64(-8.122775215987629e-18)],
        },
        "q2.xy.y180_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.008178698181705484), np.float64(0.03237995586230668), np.float64(0.07161297070883273), np.float64(0.12427153848378329), np.float64(0.18819981123533305), np.float64(0.26078055796578026), np.float64(0.3390423143761049), np.float64(0.4197810349635023), np.float64(0.4996912670207274), np.float64(0.5755014762583043), np.float64(0.6441079838027245), np.float64(0.7027020311741977), np.float64(0.7488847711888273), np.float64(0.7807654770441729)] + [0.7970389488966926] * 2 + [np.float64(0.7807654770441729), np.float64(0.7488847711888273), np.float64(0.7027020311741978), np.float64(0.6441079838027246), np.float64(0.5755014762583042), np.float64(0.4996912670207278), np.float64(0.41978103496350266), np.float64(0.3390423143761049), np.float64(0.26078055796578026), np.float64(0.18819981123533305), np.float64(0.12427153848378335), np.float64(0.07161297070883273), np.float64(0.03237995586230668), np.float64(0.008178698181705574), np.float64(4.97376533422635e-34)],
        },
        "q2.xy.y90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.003126983004355177), np.float64(0.0061198390815920935), np.float64(0.008850098650121216), np.float64(0.01120036840247391), np.float64(0.013069283439476572), np.float64(0.014375783889008968), np.float64(0.015062535734770005), np.float64(0.015098351619852601), np.float64(0.014479509505727343), np.float64(0.013229913487125702), np.float64(0.01140008983371219), np.float64(0.009065060397651153), np.float64(0.0063211828267482895), np.float64(0.003282090564423716), np.float64(7.390356687878414e-05), np.float64(-0.00317008857399804), np.float64(-0.006315047142328323), np.float64(-0.009230271640116588), np.float64(-0.011794714279261004), np.float64(-0.013902089160654973), np.float64(-0.015465360685707781), np.float64(-0.016420421832058617), np.float64(-0.016728806994270345), np.float64(-0.016379324710142425), np.float64(-0.015388541056163168), np.float64(-0.013800092889378949), np.float64(-0.011682859401474269), np.float64(-0.009128068559650903), np.float64(-0.006245459912369424), np.float64(-0.0031586650446849035), np.float64(-3.805878644356513e-18)],
        },
        "q2.xy.y90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.004078636570653104), np.float64(0.016147532707192172), np.float64(0.03571248665026998), np.float64(0.061972345309746164), np.float64(0.09385181032890981), np.float64(0.13004546999060232), np.float64(0.1690712539116968), np.float64(0.20933112162135017), np.float64(0.24917649990092675), np.float64(0.2869757893092597), np.float64(0.32118117558861325), np.float64(0.3503920101137825), np.float64(0.37341216404339866), np.float64(0.38929900760537894), np.float64(0.3974020088923109), np.float64(0.39738937161405635), np.float64(0.38926162104758816), np.float64(0.3733515818814123), np.float64(0.35031074888827024), np.float64(0.3210826085568471), np.float64(0.28686400415425145), np.float64(0.2490561262953801), np.float64(0.2092071359142363), np.float64(0.16894876917004867), np.float64(0.12992952024718216), np.float64(0.09374713813167605), np.float64(0.061883201531166276), np.float64(0.035642450999235464), np.float64(0.01609936251524915), np.float64(0.0040541502340788035), np.float64(-2.965277056285523e-20)],
        },
        "q2.xy.-y90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.0031269830043551762), np.float64(-0.006119839081592092), np.float64(-0.008850098650121213), np.float64(-0.011200368402473904), np.float64(-0.013069283439476562), np.float64(-0.014375783889008951), np.float64(-0.015062535734769985), np.float64(-0.015098351619852577), np.float64(-0.014479509505727312), np.float64(-0.013229913487125667), np.float64(-0.011400089833712152), np.float64(-0.009065060397651111), np.float64(-0.006321182826748244), np.float64(-0.0032820905644236685), np.float64(-7.390356687873545e-05), np.float64(0.0031700885739980884), np.float64(0.006315047142328369), np.float64(0.009230271640116633), np.float64(0.011794714279261046), np.float64(0.013902089160655011), np.float64(0.015465360685707816), np.float64(0.016420421832058645), np.float64(0.016728806994270373), np.float64(0.016379324710142446), np.float64(0.015388541056163186), np.float64(0.01380009288937896), np.float64(0.011682859401474276), np.float64(0.009128068559650907), np.float64(0.006245459912369426), np.float64(0.0031586650446849044), np.float64(3.805878644356513e-18)],
        },
        "q2.xy.-y90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.004078636570653104), np.float64(-0.016147532707192172), np.float64(-0.03571248665026998), np.float64(-0.061972345309746164), np.float64(-0.09385181032890981), np.float64(-0.13004546999060232), np.float64(-0.1690712539116968), np.float64(-0.20933112162135017), np.float64(-0.24917649990092675), np.float64(-0.2869757893092597), np.float64(-0.32118117558861325), np.float64(-0.3503920101137825), np.float64(-0.37341216404339866), np.float64(-0.38929900760537894), np.float64(-0.3974020088923109), np.float64(-0.39738937161405635), np.float64(-0.38926162104758816), np.float64(-0.3733515818814123), np.float64(-0.35031074888827024), np.float64(-0.3210826085568471), np.float64(-0.28686400415425145), np.float64(-0.2490561262953801), np.float64(-0.2092071359142363), np.float64(-0.16894876917004867), np.float64(-0.12992952024718216), np.float64(-0.09374713813167605), np.float64(-0.061883201531166276), np.float64(-0.035642450999235464), np.float64(-0.01609936251524915), np.float64(-0.0040541502340788035), np.float64(2.96527705628557e-20)],
        },
        "q2.xy.saturation.wf.I": {
            "type": "constant",
            "sample": 0.1,
        },
        "q2.xy.saturation.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "q2.resonator.readout.wf.I": {
            "type": "constant",
            "sample": 0.12,
        },
        "q2.resonator.readout.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "q2.resonator.const.wf.I": {
            "type": "constant",
            "sample": 0.125,
        },
        "q2.resonator.const.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "q2.resonator.readout_hi.wf.I": {
            "type": "constant",
            "sample": 0.54,
        },
        "q2.resonator.readout_hi.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "q2.z.const.wf": {
            "type": "constant",
            "sample": 1.0,
        },
        "q2.z.z0.wf": {
            "type": "constant",
            "sample": 1.0,
        },
        "q2.z.z90.wf": {
            "type": "constant",
            "sample": 0.022726030761478534,
        },
        "q2.z.z180.wf": {
            "type": "constant",
            "sample": 0.032139460921791096,
        },
        "q2.z.-z90.wf": {
            "type": "constant",
            "sample": 0.03936263993325404,
        },
        "q3.xy.x180_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0005949169681462001), np.float64(0.002377272351926353), np.float64(0.005339889235281197), np.float64(0.009470838205658619), np.float64(0.014753485389547578), np.float64(0.021166559431216012), np.float64(0.028684237144952628), np.float64(0.03727624749592173), np.float64(0.046907993490936425), np.float64(0.05754069148833957), np.float64(0.06913152736604009), np.float64(0.08163382891887183), np.float64(0.09499725379109093), np.float64(0.1091679921872745), np.float64(0.12408898354537494), np.float64(0.13970014629946415), np.float64(0.15593861980699392), np.float64(0.1727390174664175), np.float64(0.19003369000595613), np.float64(0.20775299788333992), np.float64(0.225825591699666), np.float64(0.2441786994982453), np.float64(0.2627384197915882), np.float64(0.2814300191366108), np.float64(0.3001782330598343), np.float64(0.3189075691208552), np.float64(0.3375426108937581), np.float64(0.3560083216424455), np.float64(0.3742303464670901), np.float64(0.39213531170507276), np.float64(0.4096511203808265), np.float64(0.42670724251490944), np.float64(0.4432349991233394), np.float64(0.4591678387636234), np.float64(0.474441605513926), np.float64(0.48899479730632495), np.float64(0.5027688135739303), np.float64(0.5157081912146857), np.float64(0.5277608279217048), np.float64(0.5388781919808711), np.float64(0.5490155176909228), np.float64(0.5581319856191316), np.float64(0.5661908869667511), np.float64(0.5731597713823934), np.float64(0.5790105776281411), np.float64(0.5837197465722481), np.float64(0.5872683160534483), np.float64(0.5896419972348864)] + [0.5908312321402209] * 2 + [np.float64(0.5896419972348864), np.float64(0.5872683160534483), np.float64(0.5837197465722481), np.float64(0.5790105776281411), np.float64(0.5731597713823935), np.float64(0.5661908869667511), np.float64(0.5581319856191318), np.float64(0.5490155176909228), np.float64(0.5388781919808711), np.float64(0.5277608279217049), np.float64(0.5157081912146858), np.float64(0.5027688135739303), np.float64(0.4889947973063248), np.float64(0.474441605513926), np.float64(0.4591678387636234), np.float64(0.4432349991233396), np.float64(0.4267072425149093), np.float64(0.40965112038082657), np.float64(0.39213531170507293), np.float64(0.3742303464670902), np.float64(0.3560083216424455), np.float64(0.3375426108937582), np.float64(0.3189075691208553), np.float64(0.3001782330598342), np.float64(0.2814300191366108), np.float64(0.26273841979158824), np.float64(0.2441786994982455), np.float64(0.2258255916996662), np.float64(0.20775299788333995), np.float64(0.19003369000595619), np.float64(0.17273901746641762), np.float64(0.15593861980699408), np.float64(0.13970014629946415), np.float64(0.12408898354537504), np.float64(0.10916799218727465), np.float64(0.0949972537910911), np.float64(0.08163382891887203), np.float64(0.06913152736604035), np.float64(0.0575406914883395), np.float64(0.046907993490936425), np.float64(0.03727624749592173), np.float64(0.028684237144952694), np.float64(0.021166559431216113), np.float64(0.014753485389547578), np.float64(0.009470838205658619), np.float64(0.00533988923528123), np.float64(0.0023772723519263858), np.float64(0.0005949169681462329), np.float64(0.0)],
        },
        "q3.xy.x180_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [0.0] * 100,
        },
        "q3.xy.x90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00029745848407310003), np.float64(0.0011886361759631764), np.float64(0.0026699446176405984), np.float64(0.0047354191028293096), np.float64(0.007376742694773789), np.float64(0.010583279715608006), np.float64(0.014342118572476314), np.float64(0.018638123747960866), np.float64(0.023453996745468213), np.float64(0.028770345744169784), np.float64(0.03456576368302004), np.float64(0.040816914459435916), np.float64(0.047498626895545466), np.float64(0.05458399609363725), np.float64(0.06204449177268747), np.float64(0.06985007314973207), np.float64(0.07796930990349696), np.float64(0.08636950873320876), np.float64(0.09501684500297806), np.float64(0.10387649894166996), np.float64(0.112912795849833), np.float64(0.12208934974912265), np.float64(0.1313692098957941), np.float64(0.1407150095683054), np.float64(0.15008911652991716), np.float64(0.1594537845604276), np.float64(0.16877130544687904), np.float64(0.17800416082122275), np.float64(0.18711517323354504), np.float64(0.19606765585253638), np.float64(0.20482556019041326), np.float64(0.21335362125745472), np.float64(0.2216174995616697), np.float64(0.2295839193818117), np.float64(0.237220802756963), np.float64(0.24449739865316247), np.float64(0.25138440678696516), np.float64(0.25785409560734285), np.float64(0.2638804139608524), np.float64(0.26943909599043553), np.float64(0.2745077588454614), np.float64(0.2790659928095658), np.float64(0.28309544348337556), np.float64(0.2865798856911967), np.float64(0.28950528881407056), np.float64(0.29185987328612406), np.float64(0.29363415802672416), np.float64(0.2948209986174432)] + [0.29541561607011046] * 2 + [np.float64(0.2948209986174432), np.float64(0.29363415802672416), np.float64(0.29185987328612406), np.float64(0.28950528881407056), np.float64(0.28657988569119675), np.float64(0.28309544348337556), np.float64(0.2790659928095659), np.float64(0.2745077588454614), np.float64(0.26943909599043553), np.float64(0.26388041396085243), np.float64(0.2578540956073429), np.float64(0.25138440678696516), np.float64(0.2444973986531624), np.float64(0.237220802756963), np.float64(0.2295839193818117), np.float64(0.2216174995616698), np.float64(0.21335362125745466), np.float64(0.20482556019041329), np.float64(0.19606765585253647), np.float64(0.1871151732335451), np.float64(0.17800416082122275), np.float64(0.1687713054468791), np.float64(0.15945378456042766), np.float64(0.1500891165299171), np.float64(0.1407150095683054), np.float64(0.13136920989579412), np.float64(0.12208934974912275), np.float64(0.1129127958498331), np.float64(0.10387649894166998), np.float64(0.09501684500297809), np.float64(0.08636950873320881), np.float64(0.07796930990349704), np.float64(0.06985007314973207), np.float64(0.06204449177268752), np.float64(0.05458399609363732), np.float64(0.04749862689554555), np.float64(0.04081691445943601), np.float64(0.034565763683020174), np.float64(0.02877034574416975), np.float64(0.023453996745468213), np.float64(0.018638123747960866), np.float64(0.014342118572476347), np.float64(0.010583279715608056), np.float64(0.007376742694773789), np.float64(0.0047354191028293096), np.float64(0.002669944617640615), np.float64(0.0011886361759631929), np.float64(0.00029745848407311645), np.float64(0.0)],
        },
        "q3.xy.x90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [0.0] * 100,
        },
        "q3.xy.-x90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.00029745848407310003), np.float64(-0.0011886361759631764), np.float64(-0.0026699446176405984), np.float64(-0.0047354191028293096), np.float64(-0.007376742694773789), np.float64(-0.010583279715608006), np.float64(-0.014342118572476314), np.float64(-0.018638123747960866), np.float64(-0.023453996745468213), np.float64(-0.028770345744169784), np.float64(-0.03456576368302004), np.float64(-0.040816914459435916), np.float64(-0.047498626895545466), np.float64(-0.05458399609363725), np.float64(-0.06204449177268747), np.float64(-0.06985007314973207), np.float64(-0.07796930990349696), np.float64(-0.08636950873320876), np.float64(-0.09501684500297806), np.float64(-0.10387649894166996), np.float64(-0.112912795849833), np.float64(-0.12208934974912265), np.float64(-0.1313692098957941), np.float64(-0.1407150095683054), np.float64(-0.15008911652991716), np.float64(-0.1594537845604276), np.float64(-0.16877130544687904), np.float64(-0.17800416082122275), np.float64(-0.18711517323354504), np.float64(-0.19606765585253638), np.float64(-0.20482556019041326), np.float64(-0.21335362125745472), np.float64(-0.2216174995616697), np.float64(-0.2295839193818117), np.float64(-0.237220802756963), np.float64(-0.24449739865316247), np.float64(-0.25138440678696516), np.float64(-0.25785409560734285), np.float64(-0.2638804139608524), np.float64(-0.26943909599043553), np.float64(-0.2745077588454614), np.float64(-0.2790659928095658), np.float64(-0.28309544348337556), np.float64(-0.2865798856911967), np.float64(-0.28950528881407056), np.float64(-0.29185987328612406), np.float64(-0.29363415802672416), np.float64(-0.2948209986174432)] + [-0.29541561607011046] * 2 + [np.float64(-0.2948209986174432), np.float64(-0.29363415802672416), np.float64(-0.29185987328612406), np.float64(-0.28950528881407056), np.float64(-0.28657988569119675), np.float64(-0.28309544348337556), np.float64(-0.2790659928095659), np.float64(-0.2745077588454614), np.float64(-0.26943909599043553), np.float64(-0.26388041396085243), np.float64(-0.2578540956073429), np.float64(-0.25138440678696516), np.float64(-0.2444973986531624), np.float64(-0.237220802756963), np.float64(-0.2295839193818117), np.float64(-0.2216174995616698), np.float64(-0.21335362125745466), np.float64(-0.20482556019041329), np.float64(-0.19606765585253647), np.float64(-0.1871151732335451), np.float64(-0.17800416082122275), np.float64(-0.1687713054468791), np.float64(-0.15945378456042766), np.float64(-0.1500891165299171), np.float64(-0.1407150095683054), np.float64(-0.13136920989579412), np.float64(-0.12208934974912275), np.float64(-0.1129127958498331), np.float64(-0.10387649894166998), np.float64(-0.09501684500297809), np.float64(-0.08636950873320881), np.float64(-0.07796930990349704), np.float64(-0.06985007314973207), np.float64(-0.06204449177268752), np.float64(-0.05458399609363732), np.float64(-0.04749862689554555), np.float64(-0.04081691445943601), np.float64(-0.034565763683020174), np.float64(-0.02877034574416975), np.float64(-0.023453996745468213), np.float64(-0.018638123747960866), np.float64(-0.014342118572476347), np.float64(-0.010583279715608056), np.float64(-0.007376742694773789), np.float64(-0.0047354191028293096), np.float64(-0.002669944617640615), np.float64(-0.0011886361759631929), np.float64(-0.00029745848407311645), np.float64(0.0)],
        },
        "q3.xy.-x90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(3.642815803993459e-20), np.float64(1.455659488244054e-19), np.float64(3.2697391298942625e-19), np.float64(5.799215846901145e-19), np.float64(9.033904329288343e-19), np.float64(1.2960779628200456e-18), np.float64(1.7564029602774925e-18), np.float64(2.2825118590052544e-18), np.float64(2.8722862041550087e-18), np.float64(3.52335118259602e-18), np.float64(4.233085185449432e-18), np.float64(4.9986303643819516e-18), np.float64(5.8169041391524134e-18), np.float64(6.6846116100744494e-18), np.float64(7.5982588254146e-18), np.float64(8.554166850302787e-18), np.float64(9.548486580504558e-18), np.float64(1.0577214241405347e-17), np.float64(1.1636207509797726e-17), np.float64(1.2721202193554954e-17), np.float64(1.3827829402027654e-17), np.float64(1.4951633138024476e-17), np.float64(1.6088088240540105e-17), np.float64(1.723261860598144e-17), np.float64(1.8380615614521714e-17), np.float64(1.952745668738593e-17), np.float64(2.066852390034407e-17), np.float64(2.1799222578462114e-17), np.float64(2.2914999797236344e-17), np.float64(2.401136271561335e-17), np.float64(2.5083896667075312e-17), np.float64(2.612828293594386e-17), np.float64(2.7140316147323877e-17), np.float64(2.811592120066397e-17), np.float64(2.9051169678748036e-17), np.float64(2.994229566604498e-17), np.float64(3.0785710912721305e-17), np.float64(3.15780192832568e-17), np.float64(3.231603043148364e-17), np.float64(3.299677264698433e-17), np.float64(3.361750482112078e-17), np.float64(3.41757274845113e-17), np.float64(3.466919287151163e-17), np.float64(3.509591397117384e-17), np.float64(3.5454172528238154e-17), np.float64(3.5742525961940394e-17), np.float64(3.595981317477558e-17), np.float64(3.610515922782781e-17)] + [3.6177978863840416e-17] * 2 + [np.float64(3.610515922782781e-17), np.float64(3.595981317477558e-17), np.float64(3.5742525961940394e-17), np.float64(3.5454172528238154e-17), np.float64(3.5095913971173846e-17), np.float64(3.466919287151163e-17), np.float64(3.4175727484511314e-17), np.float64(3.361750482112078e-17), np.float64(3.299677264698433e-17), np.float64(3.2316030431483644e-17), np.float64(3.157801928325681e-17), np.float64(3.0785710912721305e-17), np.float64(2.994229566604497e-17), np.float64(2.9051169678748036e-17), np.float64(2.811592120066397e-17), np.float64(2.7140316147323887e-17), np.float64(2.6128282935943854e-17), np.float64(2.5083896667075315e-17), np.float64(2.401136271561336e-17), np.float64(2.291499979723635e-17), np.float64(2.1799222578462114e-17), np.float64(2.0668523900344075e-17), np.float64(1.952745668738594e-17), np.float64(1.8380615614521708e-17), np.float64(1.723261860598144e-17), np.float64(1.6088088240540108e-17), np.float64(1.4951633138024488e-17), np.float64(1.3827829402027666e-17), np.float64(1.2721202193554955e-17), np.float64(1.1636207509797731e-17), np.float64(1.0577214241405353e-17), np.float64(9.548486580504567e-18), np.float64(8.554166850302787e-18), np.float64(7.598258825414605e-18), np.float64(6.684611610074458e-18), np.float64(5.816904139152424e-18), np.float64(4.998630364381963e-18), np.float64(4.233085185449448e-18), np.float64(3.523351182596016e-18), np.float64(2.8722862041550087e-18), np.float64(2.2825118590052544e-18), np.float64(1.7564029602774964e-18), np.float64(1.2960779628200516e-18), np.float64(9.033904329288343e-19), np.float64(5.799215846901145e-19), np.float64(3.2697391298942827e-19), np.float64(1.4556594882440742e-19), np.float64(3.64281580399366e-20), np.float64(0.0)],
        },
        "q3.xy.y180_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(3.642815803993459e-20), np.float64(1.455659488244054e-19), np.float64(3.2697391298942625e-19), np.float64(5.799215846901145e-19), np.float64(9.033904329288343e-19), np.float64(1.2960779628200456e-18), np.float64(1.7564029602774925e-18), np.float64(2.2825118590052544e-18), np.float64(2.8722862041550087e-18), np.float64(3.52335118259602e-18), np.float64(4.233085185449432e-18), np.float64(4.9986303643819516e-18), np.float64(5.8169041391524134e-18), np.float64(6.6846116100744494e-18), np.float64(7.5982588254146e-18), np.float64(8.554166850302787e-18), np.float64(9.548486580504558e-18), np.float64(1.0577214241405347e-17), np.float64(1.1636207509797726e-17), np.float64(1.2721202193554954e-17), np.float64(1.3827829402027654e-17), np.float64(1.4951633138024476e-17), np.float64(1.6088088240540105e-17), np.float64(1.723261860598144e-17), np.float64(1.8380615614521714e-17), np.float64(1.952745668738593e-17), np.float64(2.066852390034407e-17), np.float64(2.1799222578462114e-17), np.float64(2.2914999797236344e-17), np.float64(2.401136271561335e-17), np.float64(2.5083896667075312e-17), np.float64(2.612828293594386e-17), np.float64(2.7140316147323877e-17), np.float64(2.811592120066397e-17), np.float64(2.9051169678748036e-17), np.float64(2.994229566604498e-17), np.float64(3.0785710912721305e-17), np.float64(3.15780192832568e-17), np.float64(3.231603043148364e-17), np.float64(3.299677264698433e-17), np.float64(3.361750482112078e-17), np.float64(3.41757274845113e-17), np.float64(3.466919287151163e-17), np.float64(3.509591397117384e-17), np.float64(3.5454172528238154e-17), np.float64(3.5742525961940394e-17), np.float64(3.595981317477558e-17), np.float64(3.610515922782781e-17)] + [3.6177978863840416e-17] * 2 + [np.float64(3.610515922782781e-17), np.float64(3.595981317477558e-17), np.float64(3.5742525961940394e-17), np.float64(3.5454172528238154e-17), np.float64(3.5095913971173846e-17), np.float64(3.466919287151163e-17), np.float64(3.4175727484511314e-17), np.float64(3.361750482112078e-17), np.float64(3.299677264698433e-17), np.float64(3.2316030431483644e-17), np.float64(3.157801928325681e-17), np.float64(3.0785710912721305e-17), np.float64(2.994229566604497e-17), np.float64(2.9051169678748036e-17), np.float64(2.811592120066397e-17), np.float64(2.7140316147323887e-17), np.float64(2.6128282935943854e-17), np.float64(2.5083896667075315e-17), np.float64(2.401136271561336e-17), np.float64(2.291499979723635e-17), np.float64(2.1799222578462114e-17), np.float64(2.0668523900344075e-17), np.float64(1.952745668738594e-17), np.float64(1.8380615614521708e-17), np.float64(1.723261860598144e-17), np.float64(1.6088088240540108e-17), np.float64(1.4951633138024488e-17), np.float64(1.3827829402027666e-17), np.float64(1.2721202193554955e-17), np.float64(1.1636207509797731e-17), np.float64(1.0577214241405353e-17), np.float64(9.548486580504567e-18), np.float64(8.554166850302787e-18), np.float64(7.598258825414605e-18), np.float64(6.684611610074458e-18), np.float64(5.816904139152424e-18), np.float64(4.998630364381963e-18), np.float64(4.233085185449448e-18), np.float64(3.523351182596016e-18), np.float64(2.8722862041550087e-18), np.float64(2.2825118590052544e-18), np.float64(1.7564029602774964e-18), np.float64(1.2960779628200516e-18), np.float64(9.033904329288343e-19), np.float64(5.799215846901145e-19), np.float64(3.2697391298942827e-19), np.float64(1.4556594882440742e-19), np.float64(3.64281580399366e-20), np.float64(0.0)],
        },
        "q3.xy.y180_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0005949169681462001), np.float64(0.002377272351926353), np.float64(0.005339889235281197), np.float64(0.009470838205658619), np.float64(0.014753485389547578), np.float64(0.021166559431216012), np.float64(0.028684237144952628), np.float64(0.03727624749592173), np.float64(0.046907993490936425), np.float64(0.05754069148833957), np.float64(0.06913152736604009), np.float64(0.08163382891887183), np.float64(0.09499725379109093), np.float64(0.1091679921872745), np.float64(0.12408898354537494), np.float64(0.13970014629946415), np.float64(0.15593861980699392), np.float64(0.1727390174664175), np.float64(0.19003369000595613), np.float64(0.20775299788333992), np.float64(0.225825591699666), np.float64(0.2441786994982453), np.float64(0.2627384197915882), np.float64(0.2814300191366108), np.float64(0.3001782330598343), np.float64(0.3189075691208552), np.float64(0.3375426108937581), np.float64(0.3560083216424455), np.float64(0.3742303464670901), np.float64(0.39213531170507276), np.float64(0.4096511203808265), np.float64(0.42670724251490944), np.float64(0.4432349991233394), np.float64(0.4591678387636234), np.float64(0.474441605513926), np.float64(0.48899479730632495), np.float64(0.5027688135739303), np.float64(0.5157081912146857), np.float64(0.5277608279217048), np.float64(0.5388781919808711), np.float64(0.5490155176909228), np.float64(0.5581319856191316), np.float64(0.5661908869667511), np.float64(0.5731597713823934), np.float64(0.5790105776281411), np.float64(0.5837197465722481), np.float64(0.5872683160534483), np.float64(0.5896419972348864)] + [0.5908312321402209] * 2 + [np.float64(0.5896419972348864), np.float64(0.5872683160534483), np.float64(0.5837197465722481), np.float64(0.5790105776281411), np.float64(0.5731597713823935), np.float64(0.5661908869667511), np.float64(0.5581319856191318), np.float64(0.5490155176909228), np.float64(0.5388781919808711), np.float64(0.5277608279217049), np.float64(0.5157081912146858), np.float64(0.5027688135739303), np.float64(0.4889947973063248), np.float64(0.474441605513926), np.float64(0.4591678387636234), np.float64(0.4432349991233396), np.float64(0.4267072425149093), np.float64(0.40965112038082657), np.float64(0.39213531170507293), np.float64(0.3742303464670902), np.float64(0.3560083216424455), np.float64(0.3375426108937582), np.float64(0.3189075691208553), np.float64(0.3001782330598342), np.float64(0.2814300191366108), np.float64(0.26273841979158824), np.float64(0.2441786994982455), np.float64(0.2258255916996662), np.float64(0.20775299788333995), np.float64(0.19003369000595619), np.float64(0.17273901746641762), np.float64(0.15593861980699408), np.float64(0.13970014629946415), np.float64(0.12408898354537504), np.float64(0.10916799218727465), np.float64(0.0949972537910911), np.float64(0.08163382891887203), np.float64(0.06913152736604035), np.float64(0.0575406914883395), np.float64(0.046907993490936425), np.float64(0.03727624749592173), np.float64(0.028684237144952694), np.float64(0.021166559431216113), np.float64(0.014753485389547578), np.float64(0.009470838205658619), np.float64(0.00533988923528123), np.float64(0.0023772723519263858), np.float64(0.0005949169681462329), np.float64(0.0)],
        },
        "q3.xy.y90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(1.8214079019967295e-20), np.float64(7.27829744122027e-20), np.float64(1.6348695649471313e-19), np.float64(2.8996079234505725e-19), np.float64(4.516952164644171e-19), np.float64(6.480389814100228e-19), np.float64(8.782014801387463e-19), np.float64(1.1412559295026272e-18), np.float64(1.4361431020775043e-18), np.float64(1.76167559129801e-18), np.float64(2.116542592724716e-18), np.float64(2.4993151821909758e-18), np.float64(2.9084520695762067e-18), np.float64(3.3423058050372247e-18), np.float64(3.7991294127073e-18), np.float64(4.277083425151393e-18), np.float64(4.774243290252279e-18), np.float64(5.2886071207026736e-18), np.float64(5.818103754898863e-18), np.float64(6.360601096777477e-18), np.float64(6.913914701013827e-18), np.float64(7.475816569012238e-18), np.float64(8.044044120270052e-18), np.float64(8.61630930299072e-18), np.float64(9.190307807260857e-18), np.float64(9.763728343692965e-18), np.float64(1.0334261950172034e-17), np.float64(1.0899611289231057e-17), np.float64(1.1457499898618172e-17), np.float64(1.2005681357806675e-17), np.float64(1.2541948333537656e-17), np.float64(1.306414146797193e-17), np.float64(1.3570158073661939e-17), np.float64(1.4057960600331985e-17), np.float64(1.4525584839374018e-17), np.float64(1.497114783302249e-17), np.float64(1.5392855456360652e-17), np.float64(1.57890096416284e-17), np.float64(1.615801521574182e-17), np.float64(1.6498386323492166e-17), np.float64(1.680875241056039e-17), np.float64(1.708786374225565e-17), np.float64(1.7334596435755815e-17), np.float64(1.754795698558692e-17), np.float64(1.7727086264119077e-17), np.float64(1.7871262980970197e-17), np.float64(1.797990658738779e-17), np.float64(1.8052579613913905e-17)] + [1.8088989431920208e-17] * 2 + [np.float64(1.8052579613913905e-17), np.float64(1.797990658738779e-17), np.float64(1.7871262980970197e-17), np.float64(1.7727086264119077e-17), np.float64(1.7547956985586923e-17), np.float64(1.7334596435755815e-17), np.float64(1.7087863742255657e-17), np.float64(1.680875241056039e-17), np.float64(1.6498386323492166e-17), np.float64(1.6158015215741822e-17), np.float64(1.5789009641628403e-17), np.float64(1.5392855456360652e-17), np.float64(1.4971147833022484e-17), np.float64(1.4525584839374018e-17), np.float64(1.4057960600331985e-17), np.float64(1.3570158073661943e-17), np.float64(1.3064141467971927e-17), np.float64(1.2541948333537658e-17), np.float64(1.200568135780668e-17), np.float64(1.1457499898618175e-17), np.float64(1.0899611289231057e-17), np.float64(1.0334261950172038e-17), np.float64(9.76372834369297e-18), np.float64(9.190307807260854e-18), np.float64(8.61630930299072e-18), np.float64(8.044044120270054e-18), np.float64(7.475816569012244e-18), np.float64(6.913914701013833e-18), np.float64(6.3606010967774776e-18), np.float64(5.8181037548988655e-18), np.float64(5.288607120702677e-18), np.float64(4.774243290252284e-18), np.float64(4.277083425151393e-18), np.float64(3.7991294127073026e-18), np.float64(3.342305805037229e-18), np.float64(2.908452069576212e-18), np.float64(2.4993151821909816e-18), np.float64(2.116542592724724e-18), np.float64(1.761675591298008e-18), np.float64(1.4361431020775043e-18), np.float64(1.1412559295026272e-18), np.float64(8.782014801387482e-19), np.float64(6.480389814100258e-19), np.float64(4.516952164644171e-19), np.float64(2.8996079234505725e-19), np.float64(1.6348695649471414e-19), np.float64(7.278297441220371e-20), np.float64(1.82140790199683e-20), np.float64(0.0)],
        },
        "q3.xy.y90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00029745848407310003), np.float64(0.0011886361759631764), np.float64(0.0026699446176405984), np.float64(0.0047354191028293096), np.float64(0.007376742694773789), np.float64(0.010583279715608006), np.float64(0.014342118572476314), np.float64(0.018638123747960866), np.float64(0.023453996745468213), np.float64(0.028770345744169784), np.float64(0.03456576368302004), np.float64(0.040816914459435916), np.float64(0.047498626895545466), np.float64(0.05458399609363725), np.float64(0.06204449177268747), np.float64(0.06985007314973207), np.float64(0.07796930990349696), np.float64(0.08636950873320876), np.float64(0.09501684500297806), np.float64(0.10387649894166996), np.float64(0.112912795849833), np.float64(0.12208934974912265), np.float64(0.1313692098957941), np.float64(0.1407150095683054), np.float64(0.15008911652991716), np.float64(0.1594537845604276), np.float64(0.16877130544687904), np.float64(0.17800416082122275), np.float64(0.18711517323354504), np.float64(0.19606765585253638), np.float64(0.20482556019041326), np.float64(0.21335362125745472), np.float64(0.2216174995616697), np.float64(0.2295839193818117), np.float64(0.237220802756963), np.float64(0.24449739865316247), np.float64(0.25138440678696516), np.float64(0.25785409560734285), np.float64(0.2638804139608524), np.float64(0.26943909599043553), np.float64(0.2745077588454614), np.float64(0.2790659928095658), np.float64(0.28309544348337556), np.float64(0.2865798856911967), np.float64(0.28950528881407056), np.float64(0.29185987328612406), np.float64(0.29363415802672416), np.float64(0.2948209986174432)] + [0.29541561607011046] * 2 + [np.float64(0.2948209986174432), np.float64(0.29363415802672416), np.float64(0.29185987328612406), np.float64(0.28950528881407056), np.float64(0.28657988569119675), np.float64(0.28309544348337556), np.float64(0.2790659928095659), np.float64(0.2745077588454614), np.float64(0.26943909599043553), np.float64(0.26388041396085243), np.float64(0.2578540956073429), np.float64(0.25138440678696516), np.float64(0.2444973986531624), np.float64(0.237220802756963), np.float64(0.2295839193818117), np.float64(0.2216174995616698), np.float64(0.21335362125745466), np.float64(0.20482556019041329), np.float64(0.19606765585253647), np.float64(0.1871151732335451), np.float64(0.17800416082122275), np.float64(0.1687713054468791), np.float64(0.15945378456042766), np.float64(0.1500891165299171), np.float64(0.1407150095683054), np.float64(0.13136920989579412), np.float64(0.12208934974912275), np.float64(0.1129127958498331), np.float64(0.10387649894166998), np.float64(0.09501684500297809), np.float64(0.08636950873320881), np.float64(0.07796930990349704), np.float64(0.06985007314973207), np.float64(0.06204449177268752), np.float64(0.05458399609363732), np.float64(0.04749862689554555), np.float64(0.04081691445943601), np.float64(0.034565763683020174), np.float64(0.02877034574416975), np.float64(0.023453996745468213), np.float64(0.018638123747960866), np.float64(0.014342118572476347), np.float64(0.010583279715608056), np.float64(0.007376742694773789), np.float64(0.0047354191028293096), np.float64(0.002669944617640615), np.float64(0.0011886361759631929), np.float64(0.00029745848407311645), np.float64(0.0)],
        },
        "q3.xy.-y90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(1.8214079019967295e-20), np.float64(7.27829744122027e-20), np.float64(1.6348695649471313e-19), np.float64(2.8996079234505725e-19), np.float64(4.516952164644171e-19), np.float64(6.480389814100228e-19), np.float64(8.782014801387463e-19), np.float64(1.1412559295026272e-18), np.float64(1.4361431020775043e-18), np.float64(1.76167559129801e-18), np.float64(2.116542592724716e-18), np.float64(2.4993151821909758e-18), np.float64(2.9084520695762067e-18), np.float64(3.3423058050372247e-18), np.float64(3.7991294127073e-18), np.float64(4.277083425151393e-18), np.float64(4.774243290252279e-18), np.float64(5.2886071207026736e-18), np.float64(5.818103754898863e-18), np.float64(6.360601096777477e-18), np.float64(6.913914701013827e-18), np.float64(7.475816569012238e-18), np.float64(8.044044120270052e-18), np.float64(8.61630930299072e-18), np.float64(9.190307807260857e-18), np.float64(9.763728343692965e-18), np.float64(1.0334261950172034e-17), np.float64(1.0899611289231057e-17), np.float64(1.1457499898618172e-17), np.float64(1.2005681357806675e-17), np.float64(1.2541948333537656e-17), np.float64(1.306414146797193e-17), np.float64(1.3570158073661939e-17), np.float64(1.4057960600331985e-17), np.float64(1.4525584839374018e-17), np.float64(1.497114783302249e-17), np.float64(1.5392855456360652e-17), np.float64(1.57890096416284e-17), np.float64(1.615801521574182e-17), np.float64(1.6498386323492166e-17), np.float64(1.680875241056039e-17), np.float64(1.708786374225565e-17), np.float64(1.7334596435755815e-17), np.float64(1.754795698558692e-17), np.float64(1.7727086264119077e-17), np.float64(1.7871262980970197e-17), np.float64(1.797990658738779e-17), np.float64(1.8052579613913905e-17)] + [1.8088989431920208e-17] * 2 + [np.float64(1.8052579613913905e-17), np.float64(1.797990658738779e-17), np.float64(1.7871262980970197e-17), np.float64(1.7727086264119077e-17), np.float64(1.7547956985586923e-17), np.float64(1.7334596435755815e-17), np.float64(1.7087863742255657e-17), np.float64(1.680875241056039e-17), np.float64(1.6498386323492166e-17), np.float64(1.6158015215741822e-17), np.float64(1.5789009641628403e-17), np.float64(1.5392855456360652e-17), np.float64(1.4971147833022484e-17), np.float64(1.4525584839374018e-17), np.float64(1.4057960600331985e-17), np.float64(1.3570158073661943e-17), np.float64(1.3064141467971927e-17), np.float64(1.2541948333537658e-17), np.float64(1.200568135780668e-17), np.float64(1.1457499898618175e-17), np.float64(1.0899611289231057e-17), np.float64(1.0334261950172038e-17), np.float64(9.76372834369297e-18), np.float64(9.190307807260854e-18), np.float64(8.61630930299072e-18), np.float64(8.044044120270054e-18), np.float64(7.475816569012244e-18), np.float64(6.913914701013833e-18), np.float64(6.3606010967774776e-18), np.float64(5.8181037548988655e-18), np.float64(5.288607120702677e-18), np.float64(4.774243290252284e-18), np.float64(4.277083425151393e-18), np.float64(3.7991294127073026e-18), np.float64(3.342305805037229e-18), np.float64(2.908452069576212e-18), np.float64(2.4993151821909816e-18), np.float64(2.116542592724724e-18), np.float64(1.761675591298008e-18), np.float64(1.4361431020775043e-18), np.float64(1.1412559295026272e-18), np.float64(8.782014801387482e-19), np.float64(6.480389814100258e-19), np.float64(4.516952164644171e-19), np.float64(2.8996079234505725e-19), np.float64(1.6348695649471414e-19), np.float64(7.278297441220371e-20), np.float64(1.82140790199683e-20), np.float64(0.0)],
        },
        "q3.xy.-y90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.00029745848407310003), np.float64(-0.0011886361759631764), np.float64(-0.0026699446176405984), np.float64(-0.0047354191028293096), np.float64(-0.007376742694773789), np.float64(-0.010583279715608006), np.float64(-0.014342118572476314), np.float64(-0.018638123747960866), np.float64(-0.023453996745468213), np.float64(-0.028770345744169784), np.float64(-0.03456576368302004), np.float64(-0.040816914459435916), np.float64(-0.047498626895545466), np.float64(-0.05458399609363725), np.float64(-0.06204449177268747), np.float64(-0.06985007314973207), np.float64(-0.07796930990349696), np.float64(-0.08636950873320876), np.float64(-0.09501684500297806), np.float64(-0.10387649894166996), np.float64(-0.112912795849833), np.float64(-0.12208934974912265), np.float64(-0.1313692098957941), np.float64(-0.1407150095683054), np.float64(-0.15008911652991716), np.float64(-0.1594537845604276), np.float64(-0.16877130544687904), np.float64(-0.17800416082122275), np.float64(-0.18711517323354504), np.float64(-0.19606765585253638), np.float64(-0.20482556019041326), np.float64(-0.21335362125745472), np.float64(-0.2216174995616697), np.float64(-0.2295839193818117), np.float64(-0.237220802756963), np.float64(-0.24449739865316247), np.float64(-0.25138440678696516), np.float64(-0.25785409560734285), np.float64(-0.2638804139608524), np.float64(-0.26943909599043553), np.float64(-0.2745077588454614), np.float64(-0.2790659928095658), np.float64(-0.28309544348337556), np.float64(-0.2865798856911967), np.float64(-0.28950528881407056), np.float64(-0.29185987328612406), np.float64(-0.29363415802672416), np.float64(-0.2948209986174432)] + [-0.29541561607011046] * 2 + [np.float64(-0.2948209986174432), np.float64(-0.29363415802672416), np.float64(-0.29185987328612406), np.float64(-0.28950528881407056), np.float64(-0.28657988569119675), np.float64(-0.28309544348337556), np.float64(-0.2790659928095659), np.float64(-0.2745077588454614), np.float64(-0.26943909599043553), np.float64(-0.26388041396085243), np.float64(-0.2578540956073429), np.float64(-0.25138440678696516), np.float64(-0.2444973986531624), np.float64(-0.237220802756963), np.float64(-0.2295839193818117), np.float64(-0.2216174995616698), np.float64(-0.21335362125745466), np.float64(-0.20482556019041329), np.float64(-0.19606765585253647), np.float64(-0.1871151732335451), np.float64(-0.17800416082122275), np.float64(-0.1687713054468791), np.float64(-0.15945378456042766), np.float64(-0.1500891165299171), np.float64(-0.1407150095683054), np.float64(-0.13136920989579412), np.float64(-0.12208934974912275), np.float64(-0.1129127958498331), np.float64(-0.10387649894166998), np.float64(-0.09501684500297809), np.float64(-0.08636950873320881), np.float64(-0.07796930990349704), np.float64(-0.06985007314973207), np.float64(-0.06204449177268752), np.float64(-0.05458399609363732), np.float64(-0.04749862689554555), np.float64(-0.04081691445943601), np.float64(-0.034565763683020174), np.float64(-0.02877034574416975), np.float64(-0.023453996745468213), np.float64(-0.018638123747960866), np.float64(-0.014342118572476347), np.float64(-0.010583279715608056), np.float64(-0.007376742694773789), np.float64(-0.0047354191028293096), np.float64(-0.002669944617640615), np.float64(-0.0011886361759631929), np.float64(-0.00029745848407311645), np.float64(0.0)],
        },
        "q3.xy.saturation.wf.I": {
            "type": "constant",
            "sample": 0.1,
        },
        "q3.xy.saturation.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "q3.resonator.readout.wf.I": {
            "type": "constant",
            "sample": 0.2,
        },
        "q3.resonator.readout.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "q3.resonator.const.wf.I": {
            "type": "constant",
            "sample": 0.125,
        },
        "q3.resonator.const.wf.Q": {
            "type": "constant",
            "sample": 0.0,
        },
        "q3.z.const.wf": {
            "type": "constant",
            "sample": 1.0,
        },
        "q3.z.z0.wf": {
            "type": "constant",
            "sample": 1.0,
        },
        "q3.z.z90.wf": {
            "type": "constant",
            "sample": 0.022726030761478534,
        },
        "q3.z.z180.wf": {
            "type": "constant",
            "sample": 0.032139460921791096,
        },
        "q3.z.-z90.wf": {
            "type": "constant",
            "sample": 0.03936263993325404,
        },
    },
    "digital_waveforms": {
        "ON": {
            "samples": [[1, 0]],
        },
    },
    "integration_weights": {
        "q1.resonator.readout.iw1": {
            "cosine": [(np.float64(-0.9166606234826238), 8000)],
            "sine": [(np.float64(0.39966648765745594), 8000)],
        },
        "q1.resonator.readout.iw2": {
            "cosine": [(np.float64(-0.39966648765745594), 8000)],
            "sine": [(np.float64(-0.9166606234826238), 8000)],
        },
        "q1.resonator.readout.iw3": {
            "cosine": [(np.float64(0.39966648765745594), 8000)],
            "sine": [(np.float64(0.9166606234826238), 8000)],
        },
        "q2.resonator.readout.iw1": {
            "cosine": [(np.float64(-0.8644474013882459), 8000)],
            "sine": [(np.float64(0.5027232740117656), 8000)],
        },
        "q2.resonator.readout.iw2": {
            "cosine": [(np.float64(-0.5027232740117656), 8000)],
            "sine": [(np.float64(-0.8644474013882459), 8000)],
        },
        "q2.resonator.readout.iw3": {
            "cosine": [(np.float64(0.5027232740117656), 8000)],
            "sine": [(np.float64(0.8644474013882459), 8000)],
        },
        "q2.resonator.readout_hi.iw1": {
            "cosine": [(np.float64(-0.8644474013882459), 2000)],
            "sine": [(np.float64(0.5027232740117656), 2000)],
        },
        "q2.resonator.readout_hi.iw2": {
            "cosine": [(np.float64(-0.5027232740117656), 2000)],
            "sine": [(np.float64(-0.8644474013882459), 2000)],
        },
        "q2.resonator.readout_hi.iw3": {
            "cosine": [(np.float64(0.5027232740117656), 2000)],
            "sine": [(np.float64(0.8644474013882459), 2000)],
        },
        "q3.resonator.readout.iw1": {
            "cosine": [(np.float64(0.953039487922104), 5000)],
            "sine": [(np.float64(-0.30284605736442044), 5000)],
        },
        "q3.resonator.readout.iw2": {
            "cosine": [(np.float64(0.30284605736442044), 5000)],
            "sine": [(np.float64(0.953039487922104), 5000)],
        },
        "q3.resonator.readout.iw3": {
            "cosine": [(np.float64(-0.30284605736442044), 5000)],
            "sine": [(np.float64(-0.953039487922104), 5000)],
        },
    },
    "mixers": {},
    "oscillators": {},
}

loaded_config = None

