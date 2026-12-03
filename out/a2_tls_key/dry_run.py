
# Single QUA script generated at 2026-11-03 14:43:13.588703
# QUA library version: 1.4.1


from qm import CompilerOptionArguments
from qm.qua import *

with program() as prog:
    r2 = declare_output_stream("client", stream_id='r2')
    r3 = declare_output_stream("client", stream_id='r3')
    r1 = declare_output_stream("client", stream_id='r1')
    r4 = declare_output_stream("client", stream_id='r4')
    v1 = declare(int, )
    v2 = declare(int, )
    v3 = declare(int, )
    v4 = declare(int, )
    v5 = declare(int, )
    v6 = declare(fixed, )
    v7 = declare(fixed, )
    v8 = declare(fixed, )
    v9 = declare(int, )
    v10 = declare(int, value=0)
    a1 = declare(int, value=[-123395482, -122895482, -122395482, -121895482, -121395482, -120895482, -120395482, -119895482, -119395482, -118895482, -118395482, -117895482, -117395482, -116895482, -116395482, -115895482, -115395482, -114895482, -114395482, -113895482, -113395482, -112895482, -112395482, -111895482, -111395482, -110895482, -110395482, -109895482, -109395482, -108895482, -108395482, -107895482, -107395482, -106895482, -106395482, -105895482, -105395482, -104895482, -104395482, -103895482, -103395482, -102895482, -102395482, -101895482, -101395482, -100895482, -100395482, -99895482, -99395482, -98895482, -98395482, -97895482, -97395482, -96895482, -96395482, -95895482, -95395482, -94895482, -94395482, -93895482, -93395482])
    a2 = declare(int, value=[-157395482, -156895482, -156395482, -155895482, -155395482, -154895482, -154395482, -153895482, -153395482, -152895482, -152395482, -151895482, -151395482, -150895482, -150395482, -149895482, -149395482, -148895482, -148395482, -147895482, -147395482, -146895482, -146395482, -145895482, -145395482, -144895482, -144395482, -143895482, -143395482, -142895482, -142395482, -141895482, -141395482, -140895482, -140395482, -139895482, -139395482, -138895482, -138395482, -137895482, -137395482, -136895482, -136395482, -135895482, -135395482, -134895482, -134395482, -133895482, -133395482, -132895482, -132395482, -131895482, -131395482, -130895482, -130395482, -129895482, -129395482, -128895482, -128395482, -127895482, -127395482])
    a3 = declare(int, value=[-157395482, -156895482, -156395482, -155895482, -155395482, -154895482, -154395482, -153895482, -153395482, -152895482, -152395482, -151895482, -151395482, -150895482, -150395482, -149895482, -149395482, -148895482, -148395482, -147895482, -147395482, -146895482, -146395482, -145895482, -145395482, -144895482, -144395482, -143895482, -143395482, -142895482, -142395482, -141895482, -141395482, -140895482, -140395482, -139895482, -139395482, -138895482, -138395482, -137895482, -137395482, -136895482, -136395482, -135895482, -135395482, -134895482, -134395482, -133895482, -133395482, -132895482, -132395482, -131895482, -131395482, -130895482, -130395482, -129895482, -129395482, -128895482, -128395482, -127895482, -127395482])
    a4 = declare(int, value=[-183395482, -182895482, -182395482, -181895482, -181395482, -180895482, -180395482, -179895482, -179395482, -178895482, -178395482, -177895482, -177395482, -176895482, -176395482, -175895482, -175395482, -174895482, -174395482, -173895482, -173395482, -172895482, -172395482, -171895482, -171395482, -170895482, -170395482, -169895482, -169395482, -168895482, -168395482, -167895482, -167395482, -166895482, -166395482, -165895482, -165395482, -164895482, -164395482, -163895482, -163395482, -162895482, -162395482, -161895482, -161395482, -160895482, -160395482, -159895482, -159395482, -158895482, -158395482, -157895482, -157395482, -156895482, -156395482, -155895482, -155395482, -154895482, -154395482, -153895482, -153395482])
    a5 = declare(int, value=[-212395482, -211895482, -211395482, -210895482, -210395482, -209895482, -209395482, -208895482, -208395482, -207895482, -207395482, -206895482, -206395482, -205895482, -205395482, -204895482, -204395482, -203895482, -203395482, -202895482, -202395482, -201895482, -201395482, -200895482, -200395482, -199895482, -199395482, -198895482, -198395482, -197895482, -197395482, -196895482, -196395482, -195895482, -195395482, -194895482, -194395482, -193895482, -193395482, -192895482, -192395482, -191895482, -191395482, -190895482, -190395482, -189895482, -189395482, -188895482, -188395482, -187895482, -187395482, -186895482, -186395482, -185895482, -185395482, -184895482, -184395482, -183895482, -183395482, -182895482, -182395482])
    a6 = declare(fixed, value=[0.5602633594671768, 0.5686888451754134, 0.5769913112798526, 0.9149062348480628, 0.9200898810601913, 0.9252444865519899, 0.7554589597919291])
    a7 = declare(int, value=[250, 394, 621, 980, 1546, 2438, 3845, 6063, 9562, 15079, 23779, 37500])
    a8 = declare(fixed, value=[0.48764666166955334, 0.49730396871828625, 0.5067772764918101, 0.5160767177793967, 0.525211528147901, 0.5341901533770084, 0.5430203408993536, 0.5517092180632371, 0.5602633594671768, 0.5686888451754134, 0.5769913112798526, 0.585175994003464, 0.5932477683257145, 0.6012111819393738, 0.6090704852104043, 0.6168296577013266, 0.6244924317279066, 0.6320623133449205, 0.6395426010958386, 0.6469364028109172, 0.6542466506963774, 0.8991760153425821, 0.9044498201851011, 0.909693051473056, 0.9149062348480628, 0.9200898810601913, 0.9252444865519899, 0.9303705340133863, 0.9354684929092225, 0.9405388199810524])
    a9 = declare(fixed, value=[0.48764666166955334, 0.49730396871828625, 0.5067772764918101, 0.5160767177793967, 0.525211528147901, 0.5341901533770084, 0.5430203408993536, 0.5517092180632371, 0.5602633594671768, 0.5686888451754134, 0.5769913112798526, 0.585175994003464, 0.5932477683257145, 0.6012111819393738, 0.6090704852104043, 0.6168296577013266, 0.6244924317279066, 0.6320623133449205, 0.6395426010958386, 0.6469364028109172, 0.6542466506963774, 0.8991760153425821, 0.9044498201851011, 0.909693051473056, 0.9149062348480628, 0.9200898810601913, 0.9252444865519899, 0.9303705340133863, 0.9354684929092225, 0.9405388199810524])
    a10 = declare(fixed, value=[0.48764666166955334, 0.49730396871828625, 0.5067772764918101, 0.5160767177793967, 0.525211528147901, 0.5341901533770084, 0.5430203408993536, 0.5517092180632371, 0.5602633594671768, 0.5686888451754134, 0.5769913112798526, 0.585175994003464, 0.5932477683257145, 0.6012111819393738, 0.6090704852104043, 0.6168296577013266, 0.6244924317279066, 0.6320623133449205, 0.6395426010958386, 0.6469364028109172, 0.6542466506963774, 0.8991760153425821, 0.9044498201851011, 0.909693051473056, 0.9149062348480628, 0.9200898810601913, 0.9252444865519899, 0.9303705340133863, 0.9354684929092225, 0.9405388199810524])
    set_dc_offset('Q1.z', 'single', 0.6872968731654219)
    set_dc_offset('Q2.z', 'single', -0.9632057454875327)
    set_dc_offset('Q3.z', 'single', 0.7280359177446285)
    set_dc_offset('Q4.z', 'single', 0.22661656100875488)
    set_dc_offset('Q5.z', 'single', 0.01915224948364723)
    set_dc_offset('Q6.z', 'single', 0.7466991018379602)
    wait(64, 'Q6.z')
    align('Q6.z', 'Q6.xy', 'Q6.resonator')
    align()
    with for_each_((v4),(a1)):
        assign(v5, 0)
        with for_(v1,0,(v1<150),(v1+1)):
            update_frequency('Q6.xy', -108395482, 'Hz', False)
            with if_((v10==1)):
                play('x180', 'Q6.xy')
            align('Q6.z', 'Q6.xy', 'Q6.resonator')
            update_frequency('Q6.xy', v4, 'Hz', False)
            play('flux_key', 'Q6.z', duration=250, amplitude_scale=0.0)
            wait(125, 'Q6.xy')
            play('probe_pi', 'Q6.xy')
            align('Q6.z', 'Q6.xy', 'Q6.resonator')
            wait(25, 'Q6.resonator')
            measure('readout', 'Q6.resonator', dual_demod.full("iw1", "iw2", v7), dual_demod.full("iw3", "iw1", v8))
            assign(v9, Cast.to_int((v7>0.0004567599494743981)))
            assign(v5, (v5+v9))
            assign(v10, v9)
            wait(750, 'Q6.resonator')
            align('Q6.z', 'Q6.xy', 'Q6.resonator')
        save(v5, r2)
    with for_each_((v4),(a2)):
        assign(v5, 0)
        with for_(v1,0,(v1<150),(v1+1)):
            update_frequency('Q6.xy', -108395482, 'Hz', False)
            with if_((v10==1)):
                play('x180', 'Q6.xy')
            align('Q6.z', 'Q6.xy', 'Q6.resonator')
            update_frequency('Q6.xy', v4, 'Hz', False)
            play('flux_key', 'Q6.z', duration=250, amplitude_scale=0.5686888451754134)
            wait(125, 'Q6.xy')
            play('probe_pi', 'Q6.xy')
            align('Q6.z', 'Q6.xy', 'Q6.resonator')
            wait(25, 'Q6.resonator')
            measure('readout', 'Q6.resonator', dual_demod.full("iw1", "iw2", v7), dual_demod.full("iw3", "iw1", v8))
            assign(v9, Cast.to_int((v7>0.0004567599494743981)))
            assign(v5, (v5+v9))
            assign(v10, v9)
            wait(750, 'Q6.resonator')
            align('Q6.z', 'Q6.xy', 'Q6.resonator')
        save(v5, r2)
    with for_each_((v4),(a3)):
        assign(v5, 0)
        with for_(v1,0,(v1<150),(v1+1)):
            update_frequency('Q6.xy', -108395482, 'Hz', False)
            with if_((v10==1)):
                play('x180', 'Q6.xy')
            align('Q6.z', 'Q6.xy', 'Q6.resonator')
            update_frequency('Q6.xy', v4, 'Hz', False)
            play('flux_key', 'Q6.z', duration=6250, amplitude_scale=0.5686888451754134)
            wait(6125, 'Q6.xy')
            play('probe_pi', 'Q6.xy')
            align('Q6.z', 'Q6.xy', 'Q6.resonator')
            wait(25, 'Q6.resonator')
            measure('readout', 'Q6.resonator', dual_demod.full("iw1", "iw2", v7), dual_demod.full("iw3", "iw1", v8))
            assign(v9, Cast.to_int((v7>0.0004567599494743981)))
            assign(v5, (v5+v9))
            assign(v10, v9)
            wait(750, 'Q6.resonator')
            align('Q6.z', 'Q6.xy', 'Q6.resonator')
        save(v5, r2)
    with for_each_((v4),(a4)):
        assign(v5, 0)
        with for_(v1,0,(v1<150),(v1+1)):
            update_frequency('Q6.xy', -108395482, 'Hz', False)
            with if_((v10==1)):
                play('x180', 'Q6.xy')
            align('Q6.z', 'Q6.xy', 'Q6.resonator')
            update_frequency('Q6.xy', v4, 'Hz', False)
            play('flux_key', 'Q6.z', duration=6250, amplitude_scale=0.7554589597919291)
            wait(6125, 'Q6.xy')
            play('probe_pi', 'Q6.xy')
            align('Q6.z', 'Q6.xy', 'Q6.resonator')
            wait(25, 'Q6.resonator')
            measure('readout', 'Q6.resonator', dual_demod.full("iw1", "iw2", v7), dual_demod.full("iw3", "iw1", v8))
            assign(v9, Cast.to_int((v7>0.0004567599494743981)))
            assign(v5, (v5+v9))
            assign(v10, v9)
            wait(750, 'Q6.resonator')
            align('Q6.z', 'Q6.xy', 'Q6.resonator')
        save(v5, r2)
    with for_each_((v4),(a5)):
        assign(v5, 0)
        with for_(v1,0,(v1<150),(v1+1)):
            update_frequency('Q6.xy', -108395482, 'Hz', False)
            with if_((v10==1)):
                play('x180', 'Q6.xy')
            align('Q6.z', 'Q6.xy', 'Q6.resonator')
            update_frequency('Q6.xy', v4, 'Hz', False)
            play('flux_key', 'Q6.z', duration=6250, amplitude_scale=0.9200898810601913)
            wait(6125, 'Q6.xy')
            play('probe_pi', 'Q6.xy')
            align('Q6.z', 'Q6.xy', 'Q6.resonator')
            wait(25, 'Q6.resonator')
            measure('readout', 'Q6.resonator', dual_demod.full("iw1", "iw2", v7), dual_demod.full("iw3", "iw1", v8))
            assign(v9, Cast.to_int((v7>0.0004567599494743981)))
            assign(v5, (v5+v9))
            assign(v10, v9)
            wait(750, 'Q6.resonator')
            align('Q6.z', 'Q6.xy', 'Q6.resonator')
        save(v5, r2)
    update_frequency('Q6.xy', -108395482, 'Hz', False)
    with for_each_((v6),(a6)):
        with for_each_((v3),(a7)):
            assign(v5, 0)
            with for_(v1,0,(v1<150),(v1+1)):
                with if_((v10==0)):
                    play('x180', 'Q6.xy')
                align('Q6.z', 'Q6.xy', 'Q6.resonator')
                play('flux_key', 'Q6.z', duration=v3, amplitude_scale=v6)
                align('Q6.z', 'Q6.xy', 'Q6.resonator')
                measure('readout', 'Q6.resonator', dual_demod.full("iw1", "iw2", v7), dual_demod.full("iw3", "iw1", v8))
                assign(v9, Cast.to_int((v7>0.0004567599494743981)))
                assign(v5, (v5+v9))
                assign(v10, v9)
                wait(750, 'Q6.resonator')
                align('Q6.z', 'Q6.xy', 'Q6.resonator')
            save(v5, r3)
    set_dc_offset('Q3.z', 'single', 0.7280359177446285)
    wait(2500, 'Q3.z')
    align()
    with for_(v2,0,(v2<20),(v2+1)):
        save(v2, r1)
        with for_each_((v6),(a8)):
            assign(v5, 0)
            with for_(v1,0,(v1<30),(v1+1)):
                with if_((v10==0)):
                    play('x180', 'Q6.xy')
                align('Q6.z', 'Q6.xy', 'Q6.resonator')
                play('flux_key', 'Q6.z', duration=7221, amplitude_scale=v6)
                align('Q6.z', 'Q6.xy', 'Q6.resonator')
                measure('readout', 'Q6.resonator', dual_demod.full("iw1", "iw2", v7), dual_demod.full("iw3", "iw1", v8))
                assign(v9, Cast.to_int((v7>0.0004567599494743981)))
                assign(v5, (v5+v9))
                assign(v10, v9)
                wait(750, 'Q6.resonator')
                align('Q6.z', 'Q6.xy', 'Q6.resonator')
            save(v5, r4)
    set_dc_offset('Q3.z', 'single', 0.8230225215253996)
    wait(2500, 'Q3.z')
    align()
    with for_(v2,0,(v2<20),(v2+1)):
        save(v2, r1)
        with for_each_((v6),(a9)):
            assign(v5, 0)
            with for_(v1,0,(v1<30),(v1+1)):
                with if_((v10==0)):
                    play('x180', 'Q6.xy')
                align('Q6.z', 'Q6.xy', 'Q6.resonator')
                play('flux_key', 'Q6.z', duration=7221, amplitude_scale=v6)
                align('Q6.z', 'Q6.xy', 'Q6.resonator')
                measure('readout', 'Q6.resonator', dual_demod.full("iw1", "iw2", v7), dual_demod.full("iw3", "iw1", v8))
                assign(v9, Cast.to_int((v7>0.0004567599494743981)))
                assign(v5, (v5+v9))
                assign(v10, v9)
                wait(750, 'Q6.resonator')
                align('Q6.z', 'Q6.xy', 'Q6.resonator')
            save(v5, r4)
    set_dc_offset('Q3.z', 'single', 0.7280359177446285)
    wait(2500, 'Q3.z')
    align()
    with for_(v2,0,(v2<20),(v2+1)):
        save(v2, r1)
        with for_each_((v6),(a10)):
            assign(v5, 0)
            with for_(v1,0,(v1<30),(v1+1)):
                with if_((v10==0)):
                    play('x180', 'Q6.xy')
                align('Q6.z', 'Q6.xy', 'Q6.resonator')
                play('flux_key', 'Q6.z', duration=7221, amplitude_scale=v6)
                align('Q6.z', 'Q6.xy', 'Q6.resonator')
                measure('readout', 'Q6.resonator', dual_demod.full("iw1", "iw2", v7), dual_demod.full("iw3", "iw1", v8))
                assign(v9, Cast.to_int((v7>0.0004567599494743981)))
                assign(v5, (v5+v9))
                assign(v10, v9)
                wait(750, 'Q6.resonator')
                align('Q6.z', 'Q6.xy', 'Q6.resonator')
            save(v5, r4)
    set_dc_offset('Q3.z', 'single', 0.7280359177446285)
    with stream_processing():
        r1.save("n")
        r2.buffer(5, 61).save("axis")
        r3.buffer(7, 12).save("t1")
        r4.buffer(3, 20, 30).save("map")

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
            "intermediate_frequency": 72157579.4257536,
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
            },
            "intermediate_frequency": -233899527.0,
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
            "intermediate_frequency": -94154371.15159035,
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
            "intermediate_frequency": -138955225.78943157,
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
            },
            "intermediate_frequency": -63445000.0,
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
            "intermediate_frequency": -153649604.96402645,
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
            "intermediate_frequency": -103498734.33133316,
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
                "probe_pi": "Q6.xy.probe_pi.pulse",
            },
            "intermediate_frequency": -108395482.06067085,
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
                "flux_key": "Q6.z.flux_key.pulse",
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
        "Q1.z.const.pulse": {
            "operation": "control",
            "length": 100,
            "waveforms": {
                "single": "Q1.z.const.wf",
            },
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
        "Q6.xy.probe_pi.pulse": {
            "operation": "control",
            "length": 400,
            "waveforms": {
                "I": "Q6.xy.probe_pi.wf.I",
                "Q": "Q6.xy.probe_pi.wf.Q",
            },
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
        "Q6.z.flux_key.pulse": {
            "operation": "control",
            "length": 16,
            "waveforms": {
                "single": "Q6.z.flux_key.wf",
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
            "samples": [np.float64(0.0), np.float64(0.0002046378795766653), np.float64(0.0008148997504976581), np.float64(0.0018198954752190178), np.float64(0.0032016908812243024), np.float64(0.0049356277967580065), np.float64(0.006990764076484704), np.float64(0.009330425764805587), np.float64(0.01191286154346496), np.float64(0.014691987784813603), np.float64(0.017618210915235924), np.float64(0.02063931241364603), np.float64(0.02370138065223357), np.float64(0.0267497729507392), np.float64(0.029730090676378332), np.float64(0.03258914998873191), np.float64(0.035275930906638595), np.float64(0.03774248776096733), np.float64(0.03994480478621881), np.float64(0.04184358158290354), np.float64(0.04340493443410185), np.float64(0.04460100096119496), np.float64(0.04541043732867154)] + [0.04581879912537809] * 2 + [np.float64(0.04541043732867154), np.float64(0.04460100096119496), np.float64(0.04340493443410185), np.float64(0.04184358158290355), np.float64(0.039944804786218806), np.float64(0.037742487760967336), np.float64(0.0352759309066386), np.float64(0.03258914998873191), np.float64(0.02973009067637834), np.float64(0.0267497729507392), np.float64(0.02370138065223357), np.float64(0.02063931241364603), np.float64(0.017618210915235924), np.float64(0.014691987784813617), np.float64(0.011912861543464973), np.float64(0.009330425764805599), np.float64(0.006990764076484714), np.float64(0.004935627796758001), np.float64(0.0032016908812243076), np.float64(0.0018198954752190204), np.float64(0.0008148997504976606), np.float64(0.00020463787957666785), np.float64(0.0)],
        },
        "Q1.xy.x90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.0003742788745686487), np.float64(-0.0007418787337537888), np.float64(-0.0010962397493596591), np.float64(-0.0014310383406678044), np.float64(-0.0017403000188848051), np.float64(-0.002018506002036334), np.float64(-0.0022606916977622286), np.float64(-0.0024625352965847763), np.float64(-0.0026204348947012246), np.float64(-0.0027315727700424745), np.float64(-0.0027939656645901557), np.float64(-0.0028065001756629503), np.float64(-0.0027689526246138163), np.float64(-0.0026819930483807436), np.float64(-0.002547173242661721), np.float64(-0.002366899070083746), np.float64(-0.002144387527527246), np.float64(-0.0018836093387405394), np.float64(-0.0015892180966804745), np.float64(-0.0012664672200358707), np.float64(-0.0009211162058465595), np.float64(-0.000559327851142271), np.float64(-0.0001875582776836247), np.float64(0.000187558277683624), np.float64(0.0005593278511422704), np.float64(0.00092111620584656), np.float64(0.001266467220035869), np.float64(0.0015892180966804732), np.float64(0.0018836093387405396), np.float64(0.0021443875275272456), np.float64(0.0023668990700837457), np.float64(0.002547173242661721), np.float64(0.0026819930483807436), np.float64(0.0027689526246138163), np.float64(0.0028065001756629503), np.float64(0.0027939656645901557), np.float64(0.0027315727700424745), np.float64(0.002620434894701226), np.float64(0.0024625352965847776), np.float64(0.00226069169776223), np.float64(0.002018506002036335), np.float64(0.0017403000188848045), np.float64(0.0014310383406678057), np.float64(0.0010962397493596602), np.float64(0.0007418787337537899), np.float64(0.0003742788745686496), np.float64(-1.8062872958616095e-18)],
        },
        "Q1.xy.y90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0003742788745686487), np.float64(0.0007418787337537888), np.float64(0.0010962397493596593), np.float64(0.0014310383406678047), np.float64(0.0017403000188848054), np.float64(0.0020185060020363344), np.float64(0.002260691697762229), np.float64(0.002462535296584777), np.float64(0.0026204348947012255), np.float64(0.0027315727700424754), np.float64(0.002793965664590157), np.float64(0.0028065001756629516), np.float64(0.002768952624613818), np.float64(0.0026819930483807453), np.float64(0.002547173242661723), np.float64(0.0023668990700837483), np.float64(0.002144387527527248), np.float64(0.0018836093387405418), np.float64(0.001589218096680477), np.float64(0.0012664672200358733), np.float64(0.0009211162058465622), np.float64(0.0005593278511422738), np.float64(0.00018755827768362753), np.float64(-0.00018755827768362118), np.float64(-0.0005593278511422675), np.float64(-0.0009211162058465573), np.float64(-0.0012664672200358663), np.float64(-0.0015892180966804706), np.float64(-0.0018836093387405372), np.float64(-0.0021443875275272434), np.float64(-0.0023668990700837435), np.float64(-0.0025471732426617186), np.float64(-0.002681993048380742), np.float64(-0.0027689526246138145), np.float64(-0.002806500175662949), np.float64(-0.0027939656645901544), np.float64(-0.0027315727700424736), np.float64(-0.002620434894701225), np.float64(-0.0024625352965847768), np.float64(-0.0022606916977622295), np.float64(-0.0020185060020363344), np.float64(-0.0017403000188848043), np.float64(-0.0014310383406678055), np.float64(-0.00109623974935966), np.float64(-0.0007418787337537899), np.float64(-0.0003742788745686496), np.float64(1.8062872958616095e-18)],
        },
        "Q1.xy.y90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00020463787957666527), np.float64(0.0008148997504976581), np.float64(0.0018198954752190178), np.float64(0.0032016908812243024), np.float64(0.0049356277967580065), np.float64(0.006990764076484704), np.float64(0.009330425764805587), np.float64(0.01191286154346496), np.float64(0.014691987784813603), np.float64(0.017618210915235924), np.float64(0.02063931241364603), np.float64(0.02370138065223357), np.float64(0.0267497729507392), np.float64(0.029730090676378332), np.float64(0.03258914998873191), np.float64(0.035275930906638595), np.float64(0.03774248776096733), np.float64(0.03994480478621881), np.float64(0.04184358158290354), np.float64(0.04340493443410185), np.float64(0.04460100096119496), np.float64(0.04541043732867154)] + [0.04581879912537809] * 2 + [np.float64(0.04541043732867154), np.float64(0.04460100096119496), np.float64(0.04340493443410185), np.float64(0.04184358158290355), np.float64(0.039944804786218806), np.float64(0.037742487760967336), np.float64(0.0352759309066386), np.float64(0.03258914998873191), np.float64(0.02973009067637834), np.float64(0.0267497729507392), np.float64(0.02370138065223357), np.float64(0.02063931241364603), np.float64(0.017618210915235924), np.float64(0.014691987784813617), np.float64(0.011912861543464973), np.float64(0.009330425764805599), np.float64(0.006990764076484714), np.float64(0.004935627796758001), np.float64(0.0032016908812243076), np.float64(0.0018198954752190204), np.float64(0.0008148997504976606), np.float64(0.00020463787957666787), np.float64(-1.1060319776087241e-34)],
        },
        "Q1.xy.-x90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.00020463787957666525), np.float64(-0.000814899750497658), np.float64(-0.0018198954752190175), np.float64(-0.0032016908812243024), np.float64(-0.0049356277967580065), np.float64(-0.006990764076484704), np.float64(-0.009330425764805587), np.float64(-0.01191286154346496), np.float64(-0.014691987784813603), np.float64(-0.017618210915235924), np.float64(-0.02063931241364603), np.float64(-0.02370138065223357), np.float64(-0.0267497729507392), np.float64(-0.029730090676378332), np.float64(-0.03258914998873191), np.float64(-0.035275930906638595), np.float64(-0.03774248776096733), np.float64(-0.03994480478621881), np.float64(-0.04184358158290354), np.float64(-0.04340493443410185), np.float64(-0.04460100096119496), np.float64(-0.04541043732867154)] + [-0.04581879912537809] * 2 + [np.float64(-0.04541043732867154), np.float64(-0.04460100096119496), np.float64(-0.04340493443410185), np.float64(-0.04184358158290355), np.float64(-0.039944804786218806), np.float64(-0.037742487760967336), np.float64(-0.0352759309066386), np.float64(-0.03258914998873191), np.float64(-0.02973009067637834), np.float64(-0.0267497729507392), np.float64(-0.02370138065223357), np.float64(-0.02063931241364603), np.float64(-0.017618210915235924), np.float64(-0.014691987784813617), np.float64(-0.011912861543464973), np.float64(-0.009330425764805599), np.float64(-0.006990764076484714), np.float64(-0.004935627796758001), np.float64(-0.0032016908812243076), np.float64(-0.0018198954752190206), np.float64(-0.0008148997504976607), np.float64(-0.0002046378795766679), np.float64(2.2120639552174483e-34)],
        },
        "Q1.xy.-x90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0003742788745686487), np.float64(0.0007418787337537889), np.float64(0.0010962397493596593), np.float64(0.0014310383406678049), np.float64(0.0017403000188848058), np.float64(0.002018506002036335), np.float64(0.00226069169776223), np.float64(0.0024625352965847776), np.float64(0.0026204348947012263), np.float64(0.0027315727700424767), np.float64(0.0027939656645901583), np.float64(0.0028065001756629533), np.float64(0.0027689526246138197), np.float64(0.002681993048380747), np.float64(0.0025471732426617247), np.float64(0.0023668990700837504), np.float64(0.002144387527527251), np.float64(0.0018836093387405444), np.float64(0.0015892180966804797), np.float64(0.001266467220035876), np.float64(0.0009211162058465649), np.float64(0.0005593278511422765), np.float64(0.00018755827768363032), np.float64(-0.0001875582776836184), np.float64(-0.0005593278511422648), np.float64(-0.0009211162058465546), np.float64(-0.0012664672200358635), np.float64(-0.001589218096680468), np.float64(-0.0018836093387405346), np.float64(-0.002144387527527241), np.float64(-0.0023668990700837413), np.float64(-0.002547173242661717), np.float64(-0.00268199304838074), np.float64(-0.002768952624613813), np.float64(-0.0028065001756629473), np.float64(-0.002793965664590153), np.float64(-0.0027315727700424723), np.float64(-0.002620434894701224), np.float64(-0.0024625352965847763), np.float64(-0.0022606916977622286), np.float64(-0.002018506002036334), np.float64(-0.0017403000188848038), np.float64(-0.0014310383406678053), np.float64(-0.00109623974935966), np.float64(-0.0007418787337537898), np.float64(-0.0003742788745686496), np.float64(1.8062872958616095e-18)],
        },
        "Q1.xy.-y90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.0003742788745686487), np.float64(-0.0007418787337537888), np.float64(-0.001096239749359659), np.float64(-0.0014310383406678042), np.float64(-0.001740300018884805), np.float64(-0.0020185060020363335), np.float64(-0.002260691697762228), np.float64(-0.0024625352965847755), np.float64(-0.0026204348947012237), np.float64(-0.0027315727700424736), np.float64(-0.0027939656645901544), np.float64(-0.002806500175662949), np.float64(-0.0027689526246138145), np.float64(-0.002681993048380742), np.float64(-0.0025471732426617186), np.float64(-0.002366899070083744), np.float64(-0.002144387527527244), np.float64(-0.001883609338740537), np.float64(-0.0015892180966804719), np.float64(-0.001266467220035868), np.float64(-0.0009211162058465567), np.float64(-0.0005593278511422682), np.float64(-0.0001875582776836219), np.float64(0.00018755827768362682), np.float64(0.0005593278511422732), np.float64(0.0009211162058465627), np.float64(0.0012664672200358715), np.float64(0.0015892180966804758), np.float64(0.001883609338740542), np.float64(0.0021443875275272478), np.float64(0.002366899070083748), np.float64(0.002547173242661723), np.float64(0.0026819930483807453), np.float64(0.002768952624613818), np.float64(0.0028065001756629516), np.float64(0.002793965664590157), np.float64(0.0027315727700424754), np.float64(0.0026204348947012268), np.float64(0.0024625352965847785), np.float64(0.0022606916977622304), np.float64(0.0020185060020363353), np.float64(0.0017403000188848047), np.float64(0.001431038340667806), np.float64(0.0010962397493596604), np.float64(0.0007418787337537899), np.float64(0.0003742788745686496), np.float64(-1.8062872958616095e-18)],
        },
        "Q1.xy.-y90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.00020463787957666533), np.float64(-0.0008148997504976581), np.float64(-0.0018198954752190178), np.float64(-0.0032016908812243024), np.float64(-0.0049356277967580065), np.float64(-0.006990764076484704), np.float64(-0.009330425764805587), np.float64(-0.01191286154346496), np.float64(-0.014691987784813603), np.float64(-0.017618210915235924), np.float64(-0.02063931241364603), np.float64(-0.02370138065223357), np.float64(-0.0267497729507392), np.float64(-0.029730090676378332), np.float64(-0.03258914998873191), np.float64(-0.035275930906638595), np.float64(-0.03774248776096733), np.float64(-0.03994480478621881), np.float64(-0.04184358158290354), np.float64(-0.04340493443410185), np.float64(-0.04460100096119496), np.float64(-0.04541043732867154)] + [-0.04581879912537809] * 2 + [np.float64(-0.04541043732867154), np.float64(-0.04460100096119496), np.float64(-0.04340493443410185), np.float64(-0.04184358158290355), np.float64(-0.039944804786218806), np.float64(-0.037742487760967336), np.float64(-0.0352759309066386), np.float64(-0.03258914998873191), np.float64(-0.02973009067637834), np.float64(-0.0267497729507392), np.float64(-0.02370138065223357), np.float64(-0.02063931241364603), np.float64(-0.017618210915235924), np.float64(-0.014691987784813617), np.float64(-0.011912861543464973), np.float64(-0.009330425764805599), np.float64(-0.006990764076484714), np.float64(-0.004935627796758001), np.float64(-0.0032016908812243076), np.float64(-0.0018198954752190204), np.float64(-0.0008148997504976606), np.float64(-0.00020463787957666782), np.float64(-1.1060319776087241e-34)],
        },
        "Q1.xy.x180_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0004092757591533306), np.float64(0.0016297995009953161), np.float64(0.0036397909504380355), np.float64(0.006403381762448605), np.float64(0.009871255593516013), np.float64(0.013981528152969408), np.float64(0.018660851529611173), np.float64(0.02382572308692992), np.float64(0.029383975569627206), np.float64(0.03523642183047185), np.float64(0.04127862482729206), np.float64(0.04740276130446714), np.float64(0.0534995459014784), np.float64(0.059460181352756665), np.float64(0.06517829997746381), np.float64(0.07055186181327719), np.float64(0.07548497552193466), np.float64(0.07988960957243763), np.float64(0.08368716316580709), np.float64(0.0868098688682037), np.float64(0.08920200192238992), np.float64(0.09082087465734308)] + [0.09163759825075618] * 2 + [np.float64(0.09082087465734308), np.float64(0.08920200192238992), np.float64(0.0868098688682037), np.float64(0.0836871631658071), np.float64(0.07988960957243761), np.float64(0.07548497552193467), np.float64(0.0705518618132772), np.float64(0.06517829997746381), np.float64(0.05946018135275668), np.float64(0.0534995459014784), np.float64(0.04740276130446714), np.float64(0.04127862482729206), np.float64(0.03523642183047185), np.float64(0.029383975569627234), np.float64(0.023825723086929946), np.float64(0.018660851529611198), np.float64(0.013981528152969429), np.float64(0.009871255593516003), np.float64(0.006403381762448615), np.float64(0.0036397909504380407), np.float64(0.001629799500995321), np.float64(0.0004092757591533357), np.float64(0.0)],
        },
        "Q1.xy.x180_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.0007485577491372974), np.float64(-0.0014837574675075776), np.float64(-0.0021924794987193182), np.float64(-0.002862076681335609), np.float64(-0.0034806000377696103), np.float64(-0.004037012004072668), np.float64(-0.004521383395524457), np.float64(-0.004925070593169553), np.float64(-0.005240869789402449), np.float64(-0.005463145540084949), np.float64(-0.0055879313291803115), np.float64(-0.005613000351325901), np.float64(-0.0055379052492276325), np.float64(-0.005363986096761487), np.float64(-0.005094346485323442), np.float64(-0.004733798140167492), np.float64(-0.004288775055054492), np.float64(-0.0037672186774810787), np.float64(-0.003178436193360949), np.float64(-0.0025329344400717413), np.float64(-0.001842232411693119), np.float64(-0.001118655702284542), np.float64(-0.0003751165553672494), np.float64(0.000375116555367248), np.float64(0.0011186557022845407), np.float64(0.00184223241169312), np.float64(0.002532934440071738), np.float64(0.0031784361933609464), np.float64(0.003767218677481079), np.float64(0.004288775055054491), np.float64(0.004733798140167491), np.float64(0.005094346485323442), np.float64(0.005363986096761487), np.float64(0.0055379052492276325), np.float64(0.005613000351325901), np.float64(0.0055879313291803115), np.float64(0.005463145540084949), np.float64(0.005240869789402452), np.float64(0.004925070593169555), np.float64(0.00452138339552446), np.float64(0.00403701200407267), np.float64(0.003480600037769609), np.float64(0.0028620766813356115), np.float64(0.0021924794987193204), np.float64(0.0014837574675075798), np.float64(0.0007485577491372992), np.float64(-3.612574591723219e-18)],
        },
        "Q1.xy.y180_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0007485577491372974), np.float64(0.0014837574675075776), np.float64(0.0021924794987193187), np.float64(0.0028620766813356093), np.float64(0.0034806000377696107), np.float64(0.004037012004072669), np.float64(0.004521383395524458), np.float64(0.004925070593169554), np.float64(0.005240869789402451), np.float64(0.005463145540084951), np.float64(0.005587931329180314), np.float64(0.005613000351325903), np.float64(0.005537905249227636), np.float64(0.005363986096761491), np.float64(0.005094346485323446), np.float64(0.0047337981401674965), np.float64(0.004288775055054496), np.float64(0.0037672186774810835), np.float64(0.003178436193360954), np.float64(0.0025329344400717465), np.float64(0.0018422324116931243), np.float64(0.0011186557022845477), np.float64(0.00037511655536725505), np.float64(-0.00037511655536724237), np.float64(-0.001118655702284535), np.float64(-0.0018422324116931146), np.float64(-0.0025329344400717327), np.float64(-0.003178436193360941), np.float64(-0.0037672186774810744), np.float64(-0.004288775055054487), np.float64(-0.004733798140167487), np.float64(-0.005094346485323437), np.float64(-0.005363986096761484), np.float64(-0.005537905249227629), np.float64(-0.005613000351325898), np.float64(-0.005587931329180309), np.float64(-0.005463145540084947), np.float64(-0.00524086978940245), np.float64(-0.0049250705931695535), np.float64(-0.004521383395524459), np.float64(-0.004037012004072669), np.float64(-0.0034806000377696085), np.float64(-0.002862076681335611), np.float64(-0.00219247949871932), np.float64(-0.0014837574675075798), np.float64(-0.0007485577491372992), np.float64(3.612574591723219e-18)],
        },
        "Q1.xy.y180_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00040927575915333054), np.float64(0.0016297995009953161), np.float64(0.0036397909504380355), np.float64(0.006403381762448605), np.float64(0.009871255593516013), np.float64(0.013981528152969408), np.float64(0.018660851529611173), np.float64(0.02382572308692992), np.float64(0.029383975569627206), np.float64(0.03523642183047185), np.float64(0.04127862482729206), np.float64(0.04740276130446714), np.float64(0.0534995459014784), np.float64(0.059460181352756665), np.float64(0.06517829997746381), np.float64(0.07055186181327719), np.float64(0.07548497552193466), np.float64(0.07988960957243763), np.float64(0.08368716316580709), np.float64(0.0868098688682037), np.float64(0.08920200192238992), np.float64(0.09082087465734308)] + [0.09163759825075618] * 2 + [np.float64(0.09082087465734308), np.float64(0.08920200192238992), np.float64(0.0868098688682037), np.float64(0.0836871631658071), np.float64(0.07988960957243761), np.float64(0.07548497552193467), np.float64(0.0705518618132772), np.float64(0.06517829997746381), np.float64(0.05946018135275668), np.float64(0.0534995459014784), np.float64(0.04740276130446714), np.float64(0.04127862482729206), np.float64(0.03523642183047185), np.float64(0.029383975569627234), np.float64(0.023825723086929946), np.float64(0.018660851529611198), np.float64(0.013981528152969429), np.float64(0.009871255593516003), np.float64(0.006403381762448615), np.float64(0.0036397909504380407), np.float64(0.001629799500995321), np.float64(0.00040927575915333575), np.float64(-2.2120639552174483e-34)],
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
        "Q1.z.const.wf": {
            "type": "constant",
            "sample": 0.1,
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
            "samples": [np.float64(0.0), np.float64(0.00020690296036466807), np.float64(0.0008239196532293465), np.float64(0.0018400394010924651), np.float64(0.0032371295229810843), np.float64(0.004990258912572421), np.float64(0.007068142934376814), np.float64(0.009433701698799174), np.float64(0.012044721753647262), np.float64(0.014854609384186096), np.float64(0.01781322207908123), np.float64(0.02086776332470144), np.float64(0.023963724760155205), np.float64(0.027045858880282155), np.float64(0.03005916492869151), np.float64(0.03294987038756287), np.float64(0.03566639054950058), np.float64(0.03816024904785933), np.float64(0.04038694291865528), np.float64(0.04230673675701271), np.float64(0.0438853717964054), np.float64(0.04509467725715681), np.float64(0.04591307305467086)] + [0.04632595489655275] * 2 + [np.float64(0.04591307305467086), np.float64(0.04509467725715681), np.float64(0.0438853717964054), np.float64(0.04230673675701272), np.float64(0.04038694291865527), np.float64(0.038160249047859335), np.float64(0.0356663905495006), np.float64(0.03294987038756288), np.float64(0.030059164928691515), np.float64(0.027045858880282155), np.float64(0.023963724760155205), np.float64(0.02086776332470144), np.float64(0.017813222079081235), np.float64(0.01485460938418611), np.float64(0.012044721753647274), np.float64(0.009433701698799186), np.float64(0.0070681429343768245), np.float64(0.004990258912572416), np.float64(0.0032371295229810895), np.float64(0.0018400394010924677), np.float64(0.0008239196532293491), np.float64(0.00020690296036467065), np.float64(0.0)],
        },
        "Q2.xy.x90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-9.154683649018686e-05), np.float64(-0.00018146001751442151), np.float64(-0.0002681350402272437), np.float64(-0.0003500251867949737), np.float64(-0.0004256691256120968), np.float64(-0.0004937169887983832), np.float64(-0.0005529544606231898), np.float64(-0.0006023244469984413), np.float64(-0.0006409459393476745), np.float64(-0.0006681297362249572), np.float64(-0.0006833907421310184), np.float64(-0.0006864566240539243), np.float64(-0.0006772726712581285), np.float64(-0.000656002771598844), np.float64(-0.000623026486939384), np.float64(-0.0005789322798607192), np.float64(-0.0005245070125327795), np.float64(-0.00046072190514039057), np.float64(-0.00038871520443606696), np.float64(-0.00030977187169974746), np.float64(-0.00022530065257431373), np.float64(-0.00013680893796622038), np.float64(-4.5875864619055683e-05), np.float64(4.587586461905551e-05), np.float64(0.00013680893796622025), np.float64(0.00022530065257431384), np.float64(0.000309771871699747), np.float64(0.0003887152044360666), np.float64(0.0004607219051403906), np.float64(0.0005245070125327794), np.float64(0.0005789322798607191), np.float64(0.000623026486939384), np.float64(0.000656002771598844), np.float64(0.0006772726712581285), np.float64(0.0006864566240539243), np.float64(0.0006833907421310184), np.float64(0.0006681297362249572), np.float64(0.0006409459393476747), np.float64(0.0006023244469984415), np.float64(0.0005529544606231901), np.float64(0.0004937169887983834), np.float64(0.0004256691256120966), np.float64(0.000350025186794974), np.float64(0.000268135040227244), np.float64(0.00018146001751442176), np.float64(9.154683649018706e-05), np.float64(-4.418093004023258e-19)],
        },
        "Q2.xy.y90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(9.154683649018687e-05), np.float64(0.00018146001751442157), np.float64(0.0002681350402272438), np.float64(0.0003500251867949739), np.float64(0.0004256691256120971), np.float64(0.0004937169887983836), np.float64(0.0005529544606231903), np.float64(0.0006023244469984421), np.float64(0.0006409459393476754), np.float64(0.0006681297362249583), np.float64(0.0006833907421310197), np.float64(0.0006864566240539258), np.float64(0.0006772726712581302), np.float64(0.0006560027715988458), np.float64(0.0006230264869393861), np.float64(0.0005789322798607214), np.float64(0.0005245070125327819), np.float64(0.00046072190514039307), np.float64(0.00038871520443606956), np.float64(0.00030977187169975017), np.float64(0.0002253006525743165), np.float64(0.0001368089379662232), np.float64(4.587586461905852e-05), np.float64(-4.587586461905267e-05), np.float64(-0.00013680893796621743), np.float64(-0.00022530065257431108), np.float64(-0.0003097718716997443), np.float64(-0.000388715204436064), np.float64(-0.00046072190514038813), np.float64(-0.000524507012532777), np.float64(-0.000578932279860717), np.float64(-0.000623026486939382), np.float64(-0.0006560027715988422), np.float64(-0.0006772726712581269), np.float64(-0.0006864566240539228), np.float64(-0.0006833907421310171), np.float64(-0.0006681297362249562), np.float64(-0.0006409459393476738), np.float64(-0.0006023244469984408), np.float64(-0.0005529544606231896), np.float64(-0.000493716988798383), np.float64(-0.0004256691256120963), np.float64(-0.00035002518679497376), np.float64(-0.00026813504022724387), np.float64(-0.0001814600175144217), np.float64(-9.154683649018705e-05), np.float64(4.418093004023258e-19)],
        },
        "Q2.xy.y90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00020690296036466807), np.float64(0.0008239196532293465), np.float64(0.0018400394010924651), np.float64(0.0032371295229810843), np.float64(0.004990258912572421), np.float64(0.007068142934376814), np.float64(0.009433701698799174), np.float64(0.012044721753647262), np.float64(0.014854609384186096), np.float64(0.01781322207908123), np.float64(0.02086776332470144), np.float64(0.023963724760155205), np.float64(0.027045858880282155), np.float64(0.03005916492869151), np.float64(0.03294987038756287), np.float64(0.03566639054950058), np.float64(0.03816024904785933), np.float64(0.04038694291865528), np.float64(0.04230673675701271), np.float64(0.0438853717964054), np.float64(0.04509467725715681), np.float64(0.04591307305467086)] + [0.04632595489655275] * 2 + [np.float64(0.04591307305467086), np.float64(0.04509467725715681), np.float64(0.0438853717964054), np.float64(0.04230673675701272), np.float64(0.04038694291865527), np.float64(0.038160249047859335), np.float64(0.0356663905495006), np.float64(0.03294987038756288), np.float64(0.030059164928691515), np.float64(0.027045858880282155), np.float64(0.023963724760155205), np.float64(0.02086776332470144), np.float64(0.017813222079081235), np.float64(0.01485460938418611), np.float64(0.012044721753647274), np.float64(0.009433701698799186), np.float64(0.0070681429343768245), np.float64(0.004990258912572416), np.float64(0.0032371295229810895), np.float64(0.0018400394010924677), np.float64(0.0008239196532293491), np.float64(0.00020690296036467065), np.float64(-2.7053017278561984e-35)],
        },
        "Q2.xy.-x90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.00020690296036466807), np.float64(-0.0008239196532293465), np.float64(-0.0018400394010924651), np.float64(-0.0032371295229810843), np.float64(-0.004990258912572421), np.float64(-0.007068142934376814), np.float64(-0.009433701698799174), np.float64(-0.012044721753647262), np.float64(-0.014854609384186096), np.float64(-0.01781322207908123), np.float64(-0.02086776332470144), np.float64(-0.023963724760155205), np.float64(-0.027045858880282155), np.float64(-0.03005916492869151), np.float64(-0.03294987038756287), np.float64(-0.03566639054950058), np.float64(-0.03816024904785933), np.float64(-0.04038694291865528), np.float64(-0.04230673675701271), np.float64(-0.0438853717964054), np.float64(-0.04509467725715681), np.float64(-0.04591307305467086)] + [-0.04632595489655275] * 2 + [np.float64(-0.04591307305467086), np.float64(-0.04509467725715681), np.float64(-0.0438853717964054), np.float64(-0.04230673675701272), np.float64(-0.04038694291865527), np.float64(-0.038160249047859335), np.float64(-0.0356663905495006), np.float64(-0.03294987038756288), np.float64(-0.030059164928691515), np.float64(-0.027045858880282155), np.float64(-0.023963724760155205), np.float64(-0.02086776332470144), np.float64(-0.017813222079081235), np.float64(-0.01485460938418611), np.float64(-0.012044721753647274), np.float64(-0.009433701698799186), np.float64(-0.0070681429343768245), np.float64(-0.004990258912572416), np.float64(-0.0032371295229810895), np.float64(-0.0018400394010924677), np.float64(-0.0008239196532293491), np.float64(-0.00020690296036467065), np.float64(5.410603455712397e-35)],
        },
        "Q2.xy.-x90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(9.154683649018689e-05), np.float64(0.00018146001751442162), np.float64(0.0002681350402272439), np.float64(0.0003500251867949741), np.float64(0.0004256691256120974), np.float64(0.000493716988798384), np.float64(0.000552954460623191), np.float64(0.0006023244469984428), np.float64(0.0006409459393476763), np.float64(0.0006681297362249594), np.float64(0.000683390742131021), np.float64(0.0006864566240539272), np.float64(0.0006772726712581319), np.float64(0.0006560027715988477), np.float64(0.0006230264869393881), np.float64(0.0005789322798607236), np.float64(0.0005245070125327842), np.float64(0.0004607219051403955), np.float64(0.00038871520443607216), np.float64(0.0003097718716997528), np.float64(0.00022530065257431926), np.float64(0.000136808937966226), np.float64(4.5875864619061355e-05), np.float64(-4.5875864619049836e-05), np.float64(-0.00013680893796621464), np.float64(-0.0002253006525743083), np.float64(-0.00030977187169974166), np.float64(-0.0003887152044360614), np.float64(-0.0004607219051403857), np.float64(-0.0005245070125327747), np.float64(-0.0005789322798607148), np.float64(-0.00062302648693938), np.float64(-0.0006560027715988403), np.float64(-0.0006772726712581252), np.float64(-0.0006864566240539214), np.float64(-0.0006833907421310158), np.float64(-0.0006681297362249551), np.float64(-0.0006409459393476729), np.float64(-0.00060232444699844), np.float64(-0.0005529544606231889), np.float64(-0.0004937169887983825), np.float64(-0.000425669125612096), np.float64(-0.0003500251867949736), np.float64(-0.00026813504022724376), np.float64(-0.00018146001751442165), np.float64(-9.154683649018703e-05), np.float64(4.418093004023258e-19)],
        },
        "Q2.xy.-y90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-9.154683649018684e-05), np.float64(-0.00018146001751442146), np.float64(-0.0002681350402272436), np.float64(-0.0003500251867949735), np.float64(-0.00042566912561209646), np.float64(-0.0004937169887983827), np.float64(-0.0005529544606231893), np.float64(-0.0006023244469984405), np.float64(-0.0006409459393476736), np.float64(-0.0006681297362249562), np.float64(-0.0006833907421310171), np.float64(-0.0006864566240539228), np.float64(-0.0006772726712581269), np.float64(-0.0006560027715988422), np.float64(-0.000623026486939382), np.float64(-0.0005789322798607171), np.float64(-0.0005245070125327771), np.float64(-0.0004607219051403881), np.float64(-0.00038871520443606436), np.float64(-0.00030977187169974475), np.float64(-0.00022530065257431097), np.float64(-0.00013680893796621756), np.float64(-4.5875864619052844e-05), np.float64(4.5875864619058346e-05), np.float64(0.00013680893796622306), np.float64(0.0002253006525743166), np.float64(0.00030977187169974974), np.float64(0.0003887152044360692), np.float64(0.0004607219051403931), np.float64(0.0005245070125327818), np.float64(0.0005789322798607213), np.float64(0.0006230264869393861), np.float64(0.0006560027715988458), np.float64(0.0006772726712581302), np.float64(0.0006864566240539258), np.float64(0.0006833907421310197), np.float64(0.0006681297362249583), np.float64(0.0006409459393476756), np.float64(0.0006023244469984423), np.float64(0.0005529544606231907), np.float64(0.0004937169887983838), np.float64(0.00042566912561209694), np.float64(0.0003500251867949742), np.float64(0.0002681350402272441), np.float64(0.0001814600175144218), np.float64(9.154683649018707e-05), np.float64(-4.418093004023258e-19)],
        },
        "Q2.xy.-y90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.00020690296036466807), np.float64(-0.0008239196532293465), np.float64(-0.0018400394010924651), np.float64(-0.0032371295229810843), np.float64(-0.004990258912572421), np.float64(-0.007068142934376814), np.float64(-0.009433701698799174), np.float64(-0.012044721753647262), np.float64(-0.014854609384186096), np.float64(-0.01781322207908123), np.float64(-0.02086776332470144), np.float64(-0.023963724760155205), np.float64(-0.027045858880282155), np.float64(-0.03005916492869151), np.float64(-0.03294987038756287), np.float64(-0.03566639054950058), np.float64(-0.03816024904785933), np.float64(-0.04038694291865528), np.float64(-0.04230673675701271), np.float64(-0.0438853717964054), np.float64(-0.04509467725715681), np.float64(-0.04591307305467086)] + [-0.04632595489655275] * 2 + [np.float64(-0.04591307305467086), np.float64(-0.04509467725715681), np.float64(-0.0438853717964054), np.float64(-0.04230673675701272), np.float64(-0.04038694291865527), np.float64(-0.038160249047859335), np.float64(-0.0356663905495006), np.float64(-0.03294987038756288), np.float64(-0.030059164928691515), np.float64(-0.027045858880282155), np.float64(-0.023963724760155205), np.float64(-0.02086776332470144), np.float64(-0.017813222079081235), np.float64(-0.01485460938418611), np.float64(-0.012044721753647274), np.float64(-0.009433701698799186), np.float64(-0.0070681429343768245), np.float64(-0.004990258912572416), np.float64(-0.0032371295229810895), np.float64(-0.0018400394010924677), np.float64(-0.0008239196532293491), np.float64(-0.00020690296036467065), np.float64(-2.7053017278561984e-35)],
        },
        "Q2.xy.x180_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00041380592072933614), np.float64(0.001647839306458693), np.float64(0.0036800788021849303), np.float64(0.0064742590459621685), np.float64(0.009980517825144843), np.float64(0.014136285868753628), np.float64(0.018867403397598348), np.float64(0.024089443507294524), np.float64(0.02970921876837219), np.float64(0.03562644415816246), np.float64(0.04173552664940288), np.float64(0.04792744952031041), np.float64(0.05409171776056431), np.float64(0.06011832985738302), np.float64(0.06589974077512574), np.float64(0.07133278109900117), np.float64(0.07632049809571866), np.float64(0.08077388583731056), np.float64(0.08461347351402541), np.float64(0.0877707435928108), np.float64(0.09018935451431362), np.float64(0.09182614610934171)] + [0.0926519097931055] * 2 + [np.float64(0.09182614610934171), np.float64(0.09018935451431362), np.float64(0.0877707435928108), np.float64(0.08461347351402544), np.float64(0.08077388583731054), np.float64(0.07632049809571867), np.float64(0.0713327810990012), np.float64(0.06589974077512575), np.float64(0.06011832985738303), np.float64(0.05409171776056431), np.float64(0.04792744952031041), np.float64(0.04173552664940288), np.float64(0.03562644415816247), np.float64(0.02970921876837222), np.float64(0.02408944350729455), np.float64(0.018867403397598372), np.float64(0.014136285868753649), np.float64(0.009980517825144832), np.float64(0.006474259045962179), np.float64(0.0036800788021849355), np.float64(0.0016478393064586982), np.float64(0.0004138059207293413), np.float64(0.0)],
        },
        "Q2.xy.x180_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.00018309367298037372), np.float64(-0.00036292003502884303), np.float64(-0.0005362700804544874), np.float64(-0.0007000503735899474), np.float64(-0.0008513382512241936), np.float64(-0.0009874339775967664), np.float64(-0.0011059089212463796), np.float64(-0.0012046488939968826), np.float64(-0.001281891878695349), np.float64(-0.0013362594724499145), np.float64(-0.0013667814842620368), np.float64(-0.0013729132481078486), np.float64(-0.001354545342516257), np.float64(-0.001312005543197688), np.float64(-0.001246052973878768), np.float64(-0.0011578645597214385), np.float64(-0.001049014025065559), np.float64(-0.0009214438102807811), np.float64(-0.0007774304088721339), np.float64(-0.0006195437433994949), np.float64(-0.00045060130514862747), np.float64(-0.00027361787593244076), np.float64(-9.175172923811137e-05), np.float64(9.175172923811101e-05), np.float64(0.0002736178759324405), np.float64(0.0004506013051486277), np.float64(0.000619543743399494), np.float64(0.0007774304088721332), np.float64(0.0009214438102807813), np.float64(0.0010490140250655588), np.float64(0.0011578645597214382), np.float64(0.001246052973878768), np.float64(0.001312005543197688), np.float64(0.001354545342516257), np.float64(0.0013729132481078486), np.float64(0.0013667814842620368), np.float64(0.0013362594724499145), np.float64(0.0012818918786953494), np.float64(0.001204648893996883), np.float64(0.0011059089212463802), np.float64(0.0009874339775967668), np.float64(0.0008513382512241932), np.float64(0.000700050373589948), np.float64(0.000536270080454488), np.float64(0.0003629200350288435), np.float64(0.00018309367298037412), np.float64(-8.836186008046515e-19)],
        },
        "Q2.xy.y180_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00018309367298037374), np.float64(0.00036292003502884314), np.float64(0.0005362700804544876), np.float64(0.0007000503735899478), np.float64(0.0008513382512241942), np.float64(0.0009874339775967672), np.float64(0.0011059089212463807), np.float64(0.0012046488939968841), np.float64(0.0012818918786953507), np.float64(0.0013362594724499167), np.float64(0.0013667814842620394), np.float64(0.0013729132481078517), np.float64(0.0013545453425162603), np.float64(0.0013120055431976917), np.float64(0.0012460529738787722), np.float64(0.0011578645597214428), np.float64(0.0010490140250655638), np.float64(0.0009214438102807861), np.float64(0.0007774304088721391), np.float64(0.0006195437433995003), np.float64(0.000450601305148633), np.float64(0.0002736178759324464), np.float64(9.175172923811705e-05), np.float64(-9.175172923810534e-05), np.float64(-0.00027361787593243485), np.float64(-0.00045060130514862215), np.float64(-0.0006195437433994886), np.float64(-0.000777430408872128), np.float64(-0.0009214438102807763), np.float64(-0.001049014025065554), np.float64(-0.001157864559721434), np.float64(-0.001246052973878764), np.float64(-0.0013120055431976843), np.float64(-0.0013545453425162538), np.float64(-0.0013729132481078456), np.float64(-0.0013667814842620342), np.float64(-0.0013362594724499123), np.float64(-0.0012818918786953477), np.float64(-0.0012046488939968815), np.float64(-0.0011059089212463792), np.float64(-0.000987433977596766), np.float64(-0.0008513382512241926), np.float64(-0.0007000503735899475), np.float64(-0.0005362700804544877), np.float64(-0.0003629200350288434), np.float64(-0.0001830936729803741), np.float64(8.836186008046515e-19)],
        },
        "Q2.xy.y180_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00041380592072933614), np.float64(0.001647839306458693), np.float64(0.0036800788021849303), np.float64(0.0064742590459621685), np.float64(0.009980517825144843), np.float64(0.014136285868753628), np.float64(0.018867403397598348), np.float64(0.024089443507294524), np.float64(0.02970921876837219), np.float64(0.03562644415816246), np.float64(0.04173552664940288), np.float64(0.04792744952031041), np.float64(0.05409171776056431), np.float64(0.06011832985738302), np.float64(0.06589974077512574), np.float64(0.07133278109900117), np.float64(0.07632049809571866), np.float64(0.08077388583731056), np.float64(0.08461347351402541), np.float64(0.0877707435928108), np.float64(0.09018935451431362), np.float64(0.09182614610934171)] + [0.0926519097931055] * 2 + [np.float64(0.09182614610934171), np.float64(0.09018935451431362), np.float64(0.0877707435928108), np.float64(0.08461347351402544), np.float64(0.08077388583731054), np.float64(0.07632049809571867), np.float64(0.0713327810990012), np.float64(0.06589974077512575), np.float64(0.06011832985738303), np.float64(0.05409171776056431), np.float64(0.04792744952031041), np.float64(0.04173552664940288), np.float64(0.03562644415816247), np.float64(0.02970921876837222), np.float64(0.02408944350729455), np.float64(0.018867403397598372), np.float64(0.014136285868753649), np.float64(0.009980517825144832), np.float64(0.006474259045962179), np.float64(0.0036800788021849355), np.float64(0.0016478393064586982), np.float64(0.0004138059207293413), np.float64(-5.410603455712397e-35)],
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
            "samples": [np.float64(0.0), np.float64(0.00019110674638532428), np.float64(0.0007610166811246517), np.float64(0.001699559747931139), np.float64(0.0029899876235431277), np.float64(0.004609272591949517), np.float64(0.006528518474527524), np.float64(0.008713476283034762), np.float64(0.011125155393615813), np.float64(0.013720519335408613), np.float64(0.016453253777386555), np.float64(0.019274593008692872), np.float64(0.022134190163906133), np.float64(0.024981015664046438), np.float64(0.027764267840621228), np.float64(0.03043427949260307), np.float64(0.0329434041988086), np.float64(0.0352468665694133), np.float64(0.03730356126384371), np.float64(0.03907678651655369), np.float64(0.04053489908090018), np.float64(0.04165187890362906), np.float64(0.042407793453341995)] + [0.042789153416991424] * 2 + [np.float64(0.042407793453341995), np.float64(0.04165187890362906), np.float64(0.04053489908090018), np.float64(0.039076786516553705), np.float64(0.03730356126384371), np.float64(0.03524686656941331), np.float64(0.032943404198808604), np.float64(0.030434279492603078), np.float64(0.027764267840621235), np.float64(0.024981015664046438), np.float64(0.022134190163906133), np.float64(0.019274593008692872), np.float64(0.01645325377738656), np.float64(0.013720519335408625), np.float64(0.011125155393615823), np.float64(0.008713476283034774), np.float64(0.006528518474527533), np.float64(0.004609272591949512), np.float64(0.0029899876235431324), np.float64(0.0016995597479311413), np.float64(0.0007610166811246541), np.float64(0.00019110674638532667), np.float64(0.0)],
        },
        "Q3.xy.x90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.0003664162729954115), np.float64(-0.0007262938389186572), np.float64(-0.0010732106740801793), np.float64(-0.0014009760393379072), np.float64(-0.0017037409539839119), np.float64(-0.0019761025709437016), np.float64(-0.002213200590710261), np.float64(-0.002410803993503901), np.float64(-0.002565386541920457), np.float64(-0.002674189706721307), np.float64(-0.0027352718928529847), np.float64(-0.0027475430872569073), np.float64(-0.0027107843101782264), np.float64(-0.002625651522864742), np.float64(-0.002493663921922897), np.float64(-0.002317176829218343), np.float64(-0.0020993396611014496), np.float64(-0.0018440397269979206), np.float64(-0.0015558328602800022), np.float64(-0.0012398621193120223), np.float64(-0.0009017660094520389), np.float64(-0.0005475778637901527), np.float64(-0.00018361817817656994), np.float64(0.00018361817817656926), np.float64(0.0005475778637901522), np.float64(0.0009017660094520393), np.float64(0.0012398621193120208), np.float64(0.001555832860280001), np.float64(0.0018440397269979209), np.float64(0.002099339661101449), np.float64(0.002317176829218343), np.float64(0.0024936639219228967), np.float64(0.002625651522864742), np.float64(0.0027107843101782264), np.float64(0.0027475430872569073), np.float64(0.0027352718928529847), np.float64(0.002674189706721307), np.float64(0.002565386541920458), np.float64(0.002410803993503902), np.float64(0.002213200590710262), np.float64(0.0019761025709437025), np.float64(0.0017037409539839112), np.float64(0.0014009760393379085), np.float64(0.0010732106740801804), np.float64(0.0007262938389186583), np.float64(0.0003664162729954123), np.float64(-1.7683420141501378e-18)],
        },
        "Q3.xy.y90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0003664162729954115), np.float64(0.0007262938389186572), np.float64(0.0010732106740801793), np.float64(0.0014009760393379075), np.float64(0.001703740953983912), np.float64(0.001976102570943702), np.float64(0.0022132005907102613), np.float64(0.002410803993503902), np.float64(0.002565386541920458), np.float64(0.0026741897067213078), np.float64(0.002735271892852986), np.float64(0.0027475430872569086), np.float64(0.002710784310178228), np.float64(0.002625651522864744), np.float64(0.002493663921922899), np.float64(0.0023171768292183452), np.float64(0.0020993396611014518), np.float64(0.001844039726997923), np.float64(0.0015558328602800046), np.float64(0.0012398621193120247), np.float64(0.0009017660094520415), np.float64(0.0005475778637901553), np.float64(0.00018361817817657257), np.float64(-0.00018361817817656663), np.float64(-0.0005475778637901496), np.float64(-0.0009017660094520367), np.float64(-0.0012398621193120184), np.float64(-0.0015558328602799985), np.float64(-0.0018440397269979185), np.float64(-0.002099339661101447), np.float64(-0.002317176829218341), np.float64(-0.002493663921922895), np.float64(-0.0026256515228647403), np.float64(-0.0027107843101782246), np.float64(-0.002747543087256906), np.float64(-0.0027352718928529834), np.float64(-0.002674189706721306), np.float64(-0.002565386541920457), np.float64(-0.002410803993503901), np.float64(-0.0022132005907102618), np.float64(-0.001976102570943702), np.float64(-0.001703740953983911), np.float64(-0.0014009760393379083), np.float64(-0.0010732106740801804), np.float64(-0.0007262938389186583), np.float64(-0.0003664162729954123), np.float64(1.7683420141501378e-18)],
        },
        "Q3.xy.y90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00019110674638532426), np.float64(0.0007610166811246517), np.float64(0.001699559747931139), np.float64(0.0029899876235431277), np.float64(0.004609272591949517), np.float64(0.006528518474527524), np.float64(0.008713476283034762), np.float64(0.011125155393615813), np.float64(0.013720519335408613), np.float64(0.016453253777386555), np.float64(0.019274593008692872), np.float64(0.022134190163906133), np.float64(0.024981015664046438), np.float64(0.027764267840621228), np.float64(0.03043427949260307), np.float64(0.0329434041988086), np.float64(0.0352468665694133), np.float64(0.03730356126384371), np.float64(0.03907678651655369), np.float64(0.04053489908090018), np.float64(0.04165187890362906), np.float64(0.042407793453341995)] + [0.042789153416991424] * 2 + [np.float64(0.042407793453341995), np.float64(0.04165187890362906), np.float64(0.04053489908090018), np.float64(0.039076786516553705), np.float64(0.03730356126384371), np.float64(0.03524686656941331), np.float64(0.032943404198808604), np.float64(0.030434279492603078), np.float64(0.027764267840621235), np.float64(0.024981015664046438), np.float64(0.022134190163906133), np.float64(0.019274593008692872), np.float64(0.01645325377738656), np.float64(0.013720519335408625), np.float64(0.011125155393615823), np.float64(0.008713476283034774), np.float64(0.006528518474527533), np.float64(0.004609272591949512), np.float64(0.0029899876235431324), np.float64(0.0016995597479311413), np.float64(0.0007610166811246541), np.float64(0.0001911067463853267), np.float64(-1.082797193713375e-34)],
        },
        "Q3.xy.-x90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.00019110674638532423), np.float64(-0.0007610166811246516), np.float64(-0.0016995597479311387), np.float64(-0.0029899876235431277), np.float64(-0.004609272591949517), np.float64(-0.006528518474527524), np.float64(-0.008713476283034762), np.float64(-0.011125155393615813), np.float64(-0.013720519335408613), np.float64(-0.016453253777386555), np.float64(-0.019274593008692872), np.float64(-0.022134190163906133), np.float64(-0.024981015664046438), np.float64(-0.027764267840621228), np.float64(-0.03043427949260307), np.float64(-0.0329434041988086), np.float64(-0.0352468665694133), np.float64(-0.03730356126384371), np.float64(-0.03907678651655369), np.float64(-0.04053489908090018), np.float64(-0.04165187890362906), np.float64(-0.042407793453341995)] + [-0.042789153416991424] * 2 + [np.float64(-0.042407793453341995), np.float64(-0.04165187890362906), np.float64(-0.04053489908090018), np.float64(-0.039076786516553705), np.float64(-0.03730356126384371), np.float64(-0.03524686656941331), np.float64(-0.032943404198808604), np.float64(-0.030434279492603078), np.float64(-0.027764267840621235), np.float64(-0.024981015664046438), np.float64(-0.022134190163906133), np.float64(-0.019274593008692872), np.float64(-0.01645325377738656), np.float64(-0.013720519335408625), np.float64(-0.011125155393615823), np.float64(-0.008713476283034774), np.float64(-0.006528518474527533), np.float64(-0.004609272591949512), np.float64(-0.0029899876235431324), np.float64(-0.0016995597479311415), np.float64(-0.0007610166811246542), np.float64(-0.00019110674638532672), np.float64(2.16559438742675e-34)],
        },
        "Q3.xy.-x90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0003664162729954115), np.float64(0.0007262938389186573), np.float64(0.0010732106740801795), np.float64(0.0014009760393379077), np.float64(0.0017037409539839125), np.float64(0.0019761025709437025), np.float64(0.0022132005907102618), np.float64(0.0024108039935039024), np.float64(0.002565386541920459), np.float64(0.002674189706721309), np.float64(0.002735271892852987), np.float64(0.00274754308725691), np.float64(0.0027107843101782294), np.float64(0.0026256515228647455), np.float64(0.002493663921922901), np.float64(0.002317176829218347), np.float64(0.002099339661101454), np.float64(0.0018440397269979252), np.float64(0.001555832860280007), np.float64(0.0012398621193120273), np.float64(0.000901766009452044), np.float64(0.0005475778637901579), np.float64(0.00018361817817657517), np.float64(-0.00018361817817656403), np.float64(-0.000547577863790147), np.float64(-0.0009017660094520342), np.float64(-0.0012398621193120158), np.float64(-0.0015558328602799962), np.float64(-0.0018440397269979163), np.float64(-0.002099339661101445), np.float64(-0.002317176829218339), np.float64(-0.0024936639219228928), np.float64(-0.0026256515228647386), np.float64(-0.0027107843101782233), np.float64(-0.0027475430872569047), np.float64(-0.0027352718928529826), np.float64(-0.0026741897067213047), np.float64(-0.0025653865419204562), np.float64(-0.0024108039935039007), np.float64(-0.0022132005907102613), np.float64(-0.0019761025709437016), np.float64(-0.0017037409539839106), np.float64(-0.001400976039337908), np.float64(-0.0010732106740801801), np.float64(-0.0007262938389186582), np.float64(-0.0003664162729954123), np.float64(1.7683420141501378e-18)],
        },
        "Q3.xy.-y90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.0003664162729954115), np.float64(-0.0007262938389186572), np.float64(-0.0010732106740801793), np.float64(-0.001400976039337907), np.float64(-0.0017037409539839116), np.float64(-0.001976102570943701), np.float64(-0.0022132005907102605), np.float64(-0.0024108039935039002), np.float64(-0.0025653865419204562), np.float64(-0.002674189706721306), np.float64(-0.0027352718928529834), np.float64(-0.002747543087256906), np.float64(-0.0027107843101782246), np.float64(-0.0026256515228647403), np.float64(-0.0024936639219228954), np.float64(-0.002317176829218341), np.float64(-0.0020993396611014474), np.float64(-0.0018440397269979183), np.float64(-0.0015558328602799998), np.float64(-0.00123986211931202), np.float64(-0.0009017660094520363), np.float64(-0.0005475778637901501), np.float64(-0.0001836181781765673), np.float64(0.0001836181781765719), np.float64(0.0005475778637901548), np.float64(0.0009017660094520419), np.float64(0.0012398621193120231), np.float64(0.0015558328602800033), np.float64(0.0018440397269979232), np.float64(0.0020993396611014513), np.float64(0.0023171768292183452), np.float64(0.0024936639219228984), np.float64(0.002625651522864744), np.float64(0.002710784310178228), np.float64(0.0027475430872569086), np.float64(0.002735271892852986), np.float64(0.0026741897067213078), np.float64(0.002565386541920459), np.float64(0.002410803993503903), np.float64(0.0022132005907102626), np.float64(0.001976102570943703), np.float64(0.0017037409539839114), np.float64(0.0014009760393379088), np.float64(0.0010732106740801804), np.float64(0.0007262938389186583), np.float64(0.0003664162729954123), np.float64(-1.7683420141501378e-18)],
        },
        "Q3.xy.-y90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.0001911067463853243), np.float64(-0.0007610166811246517), np.float64(-0.001699559747931139), np.float64(-0.0029899876235431277), np.float64(-0.004609272591949517), np.float64(-0.006528518474527524), np.float64(-0.008713476283034762), np.float64(-0.011125155393615813), np.float64(-0.013720519335408613), np.float64(-0.016453253777386555), np.float64(-0.019274593008692872), np.float64(-0.022134190163906133), np.float64(-0.024981015664046438), np.float64(-0.027764267840621228), np.float64(-0.03043427949260307), np.float64(-0.0329434041988086), np.float64(-0.0352468665694133), np.float64(-0.03730356126384371), np.float64(-0.03907678651655369), np.float64(-0.04053489908090018), np.float64(-0.04165187890362906), np.float64(-0.042407793453341995)] + [-0.042789153416991424] * 2 + [np.float64(-0.042407793453341995), np.float64(-0.04165187890362906), np.float64(-0.04053489908090018), np.float64(-0.039076786516553705), np.float64(-0.03730356126384371), np.float64(-0.03524686656941331), np.float64(-0.032943404198808604), np.float64(-0.030434279492603078), np.float64(-0.027764267840621235), np.float64(-0.024981015664046438), np.float64(-0.022134190163906133), np.float64(-0.019274593008692872), np.float64(-0.01645325377738656), np.float64(-0.013720519335408625), np.float64(-0.011125155393615823), np.float64(-0.008713476283034774), np.float64(-0.006528518474527533), np.float64(-0.004609272591949512), np.float64(-0.0029899876235431324), np.float64(-0.0016995597479311413), np.float64(-0.0007610166811246541), np.float64(-0.00019110674638532664), np.float64(-1.082797193713375e-34)],
        },
        "Q3.xy.x180_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00038221349277064857), np.float64(0.0015220333622493034), np.float64(0.003399119495862278), np.float64(0.005979975247086255), np.float64(0.009218545183899035), np.float64(0.013057036949055047), np.float64(0.017426952566069524), np.float64(0.022250310787231626), np.float64(0.027441038670817226), np.float64(0.03290650755477311), np.float64(0.038549186017385745), np.float64(0.044268380327812266), np.float64(0.049962031328092876), np.float64(0.055528535681242455), np.float64(0.06086855898520614), np.float64(0.0658868083976172), np.float64(0.0704937331388266), np.float64(0.07460712252768742), np.float64(0.07815357303310738), np.float64(0.08106979816180036), np.float64(0.08330375780725811), np.float64(0.08481558690668399)] + [0.08557830683398285] * 2 + [np.float64(0.08481558690668399), np.float64(0.08330375780725811), np.float64(0.08106979816180036), np.float64(0.07815357303310741), np.float64(0.07460712252768742), np.float64(0.07049373313882662), np.float64(0.06588680839761721), np.float64(0.060868558985206156), np.float64(0.05552853568124247), np.float64(0.049962031328092876), np.float64(0.044268380327812266), np.float64(0.038549186017385745), np.float64(0.03290650755477312), np.float64(0.02744103867081725), np.float64(0.022250310787231647), np.float64(0.017426952566069548), np.float64(0.013057036949055066), np.float64(0.009218545183899024), np.float64(0.005979975247086265), np.float64(0.0033991194958622826), np.float64(0.0015220333622493081), np.float64(0.00038221349277065334), np.float64(0.0)],
        },
        "Q3.xy.x180_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.000732832545990823), np.float64(-0.0014525876778373145), np.float64(-0.0021464213481603585), np.float64(-0.0028019520786758145), np.float64(-0.0034074819079678237), np.float64(-0.003952205141887403), np.float64(-0.004426401181420522), np.float64(-0.004821607987007802), np.float64(-0.005130773083840914), np.float64(-0.005348379413442614), np.float64(-0.0054705437857059695), np.float64(-0.005495086174513815), np.float64(-0.005421568620356453), np.float64(-0.005251303045729484), np.float64(-0.004987327843845794), np.float64(-0.004634353658436686), np.float64(-0.004198679322202899), np.float64(-0.0036880794539958413), np.float64(-0.0031116657205600045), np.float64(-0.0024797242386240446), np.float64(-0.0018035320189040778), np.float64(-0.0010951557275803055), np.float64(-0.0003672363563531399), np.float64(0.0003672363563531385), np.float64(0.0010951557275803044), np.float64(0.0018035320189040787), np.float64(0.0024797242386240415), np.float64(0.003111665720560002), np.float64(0.0036880794539958417), np.float64(0.004198679322202898), np.float64(0.004634353658436686), np.float64(0.004987327843845793), np.float64(0.005251303045729484), np.float64(0.005421568620356453), np.float64(0.005495086174513815), np.float64(0.0054705437857059695), np.float64(0.005348379413442614), np.float64(0.005130773083840916), np.float64(0.004821607987007804), np.float64(0.004426401181420524), np.float64(0.003952205141887405), np.float64(0.0034074819079678224), np.float64(0.002801952078675817), np.float64(0.0021464213481603607), np.float64(0.0014525876778373166), np.float64(0.0007328325459908246), np.float64(-3.5366840283002755e-18)],
        },
        "Q3.xy.y180_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.000732832545990823), np.float64(0.0014525876778373145), np.float64(0.0021464213481603585), np.float64(0.002801952078675815), np.float64(0.003407481907967824), np.float64(0.003952205141887404), np.float64(0.004426401181420523), np.float64(0.004821607987007804), np.float64(0.005130773083840916), np.float64(0.0053483794134426155), np.float64(0.005470543785705972), np.float64(0.005495086174513817), np.float64(0.005421568620356456), np.float64(0.005251303045729488), np.float64(0.004987327843845798), np.float64(0.0046343536584366905), np.float64(0.0041986793222029035), np.float64(0.003688079453995846), np.float64(0.0031116657205600092), np.float64(0.0024797242386240493), np.float64(0.001803532018904083), np.float64(0.0010951557275803107), np.float64(0.00036723635635314513), np.float64(-0.00036723635635313326), np.float64(-0.0010951557275802992), np.float64(-0.0018035320189040735), np.float64(-0.0024797242386240368), np.float64(-0.003111665720559997), np.float64(-0.003688079453995837), np.float64(-0.004198679322202894), np.float64(-0.004634353658436682), np.float64(-0.00498732784384579), np.float64(-0.005251303045729481), np.float64(-0.005421568620356449), np.float64(-0.005495086174513812), np.float64(-0.005470543785705967), np.float64(-0.005348379413442612), np.float64(-0.005130773083840914), np.float64(-0.004821607987007802), np.float64(-0.0044264011814205235), np.float64(-0.003952205141887404), np.float64(-0.003407481907967822), np.float64(-0.0028019520786758166), np.float64(-0.0021464213481603607), np.float64(-0.0014525876778373166), np.float64(-0.0007328325459908246), np.float64(3.5366840283002755e-18)],
        },
        "Q3.xy.y180_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0003822134927706485), np.float64(0.0015220333622493034), np.float64(0.003399119495862278), np.float64(0.005979975247086255), np.float64(0.009218545183899035), np.float64(0.013057036949055047), np.float64(0.017426952566069524), np.float64(0.022250310787231626), np.float64(0.027441038670817226), np.float64(0.03290650755477311), np.float64(0.038549186017385745), np.float64(0.044268380327812266), np.float64(0.049962031328092876), np.float64(0.055528535681242455), np.float64(0.06086855898520614), np.float64(0.0658868083976172), np.float64(0.0704937331388266), np.float64(0.07460712252768742), np.float64(0.07815357303310738), np.float64(0.08106979816180036), np.float64(0.08330375780725811), np.float64(0.08481558690668399)] + [0.08557830683398285] * 2 + [np.float64(0.08481558690668399), np.float64(0.08330375780725811), np.float64(0.08106979816180036), np.float64(0.07815357303310741), np.float64(0.07460712252768742), np.float64(0.07049373313882662), np.float64(0.06588680839761721), np.float64(0.060868558985206156), np.float64(0.05552853568124247), np.float64(0.049962031328092876), np.float64(0.044268380327812266), np.float64(0.038549186017385745), np.float64(0.03290650755477312), np.float64(0.02744103867081725), np.float64(0.022250310787231647), np.float64(0.017426952566069548), np.float64(0.013057036949055066), np.float64(0.009218545183899024), np.float64(0.005979975247086265), np.float64(0.0033991194958622826), np.float64(0.0015220333622493081), np.float64(0.0003822134927706534), np.float64(-2.16559438742675e-34)],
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
            "samples": [np.float64(0.0), np.float64(0.00019656806735802136), np.float64(0.0007827645076133012), np.float64(0.0017481286314022298), np.float64(0.003075433493065894), np.float64(0.004740993305903469), np.float64(0.006715086115597026), np.float64(0.008962484189190453), np.float64(0.011443082654818634), np.float64(0.014112615174095957), np.float64(0.016923443875973516), np.float64(0.01982540945567655), np.float64(0.022766726268686414), np.float64(0.025694906446793855), np.float64(0.02855769654535066), np.float64(0.031304010007227344), np.float64(0.03388483880363533), np.float64(0.036254127983561764), np.float64(0.038369597525461346), np.float64(0.04019349682524246), np.float64(0.041693278356691565), np.float64(0.04284217848284945), np.float64(0.043619695053746875)] + [0.044011953267756476] * 2 + [np.float64(0.043619695053746875), np.float64(0.04284217848284945), np.float64(0.041693278356691565), np.float64(0.040193496825242474), np.float64(0.03836959752546134), np.float64(0.03625412798356177), np.float64(0.033884838803635346), np.float64(0.03130401000722735), np.float64(0.028557696545350668), np.float64(0.025694906446793855), np.float64(0.022766726268686414), np.float64(0.01982540945567655), np.float64(0.01692344387597352), np.float64(0.014112615174095969), np.float64(0.011443082654818646), np.float64(0.008962484189190465), np.float64(0.006715086115597036), np.float64(0.004740993305903465), np.float64(0.0030754334930658987), np.float64(0.0017481286314022322), np.float64(0.0007827645076133037), np.float64(0.00019656806735802383), np.float64(0.0)],
        },
        "Q4.xy.x90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(8.69740321254973e-05), np.float64(0.00017239601058726203), np.float64(0.0002547415781559598), np.float64(0.0003325412762275244), np.float64(0.00040440676734675976), np.float64(0.00046905561012211804), np.float64(0.0005253341444227133), np.float64(0.0005722380784706885), np.float64(0.0006089304104517824), np.float64(0.000634756364832535), np.float64(0.0006492550768451936), np.float64(0.0006521678166304116), np.float64(0.0006434426062777172), np.float64(0.0006232351473725587), np.float64(0.0005919060424978222), np.float64(0.0005500143602721975), np.float64(0.0004983076587574334), np.float64(0.00043770864526701536), np.float64(0.00036929871063229726), np.float64(0.00029429863175749676), np.float64(0.0002140467868269194), np.float64(0.00012997527191455367), np.float64(4.358434519570115e-05), np.float64(-4.358434519570099e-05), np.float64(-0.0001299752719145535), np.float64(-0.0002140467868269195), np.float64(-0.0002942986317574963), np.float64(-0.0003692987106322969), np.float64(-0.00043770864526701547), np.float64(-0.0004983076587574333), np.float64(-0.0005500143602721975), np.float64(-0.0005919060424978222), np.float64(-0.0006232351473725587), np.float64(-0.0006434426062777172), np.float64(-0.0006521678166304116), np.float64(-0.0006492550768451936), np.float64(-0.000634756364832535), np.float64(-0.0006089304104517826), np.float64(-0.0005722380784706887), np.float64(-0.0005253341444227136), np.float64(-0.00046905561012211826), np.float64(-0.0004044067673467596), np.float64(-0.0003325412762275247), np.float64(-0.00025474157815596007), np.float64(-0.0001723960105872623), np.float64(-8.69740321254975e-05), np.float64(4.197407333748157e-19)],
        },
        "Q4.xy.y90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-8.697403212549729e-05), np.float64(-0.00017239601058726198), np.float64(-0.0002547415781559597), np.float64(-0.00033254127622752425), np.float64(-0.0004044067673467595), np.float64(-0.0004690556101221176), np.float64(-0.0005253341444227127), np.float64(-0.0005722380784706878), np.float64(-0.0006089304104517815), np.float64(-0.000634756364832534), np.float64(-0.0006492550768451924), np.float64(-0.0006521678166304102), np.float64(-0.0006434426062777156), np.float64(-0.000623235147372557), np.float64(-0.0005919060424978203), np.float64(-0.0005500143602721955), np.float64(-0.0004983076587574312), np.float64(-0.00043770864526701303), np.float64(-0.0003692987106322948), np.float64(-0.0002942986317574942), np.float64(-0.00021404678682691676), np.float64(-0.000129975271914551), np.float64(-4.358434519569845e-05), np.float64(4.358434519570369e-05), np.float64(0.0001299752719145562), np.float64(0.00021404678682692213), np.float64(0.0002942986317574989), np.float64(0.0003692987106322993), np.float64(0.0004377086452670178), np.float64(0.0004983076587574355), np.float64(0.0005500143602721996), np.float64(0.0005919060424978242), np.float64(0.0006232351473725604), np.float64(0.0006434426062777188), np.float64(0.000652167816630413), np.float64(0.0006492550768451948), np.float64(0.0006347563648325361), np.float64(0.0006089304104517835), np.float64(0.0005722380784706893), np.float64(0.0005253341444227142), np.float64(0.0004690556101221187), np.float64(0.00040440676734675987), np.float64(0.00033254127622752485), np.float64(0.0002547415781559602), np.float64(0.00017239601058726236), np.float64(8.697403212549752e-05), np.float64(-4.197407333748157e-19)],
        },
        "Q4.xy.y90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00019656806735802136), np.float64(0.0007827645076133012), np.float64(0.0017481286314022298), np.float64(0.003075433493065894), np.float64(0.004740993305903469), np.float64(0.006715086115597026), np.float64(0.008962484189190453), np.float64(0.011443082654818634), np.float64(0.014112615174095957), np.float64(0.016923443875973516), np.float64(0.01982540945567655), np.float64(0.022766726268686414), np.float64(0.025694906446793855), np.float64(0.02855769654535066), np.float64(0.031304010007227344), np.float64(0.03388483880363533), np.float64(0.036254127983561764), np.float64(0.038369597525461346), np.float64(0.04019349682524246), np.float64(0.041693278356691565), np.float64(0.04284217848284945), np.float64(0.043619695053746875)] + [0.044011953267756476] * 2 + [np.float64(0.043619695053746875), np.float64(0.04284217848284945), np.float64(0.041693278356691565), np.float64(0.040193496825242474), np.float64(0.03836959752546134), np.float64(0.03625412798356177), np.float64(0.033884838803635346), np.float64(0.03130401000722735), np.float64(0.028557696545350668), np.float64(0.025694906446793855), np.float64(0.022766726268686414), np.float64(0.01982540945567655), np.float64(0.01692344387597352), np.float64(0.014112615174095969), np.float64(0.011443082654818646), np.float64(0.008962484189190465), np.float64(0.006715086115597036), np.float64(0.004740993305903465), np.float64(0.0030754334930658987), np.float64(0.0017481286314022322), np.float64(0.0007827645076133037), np.float64(0.00019656806735802383), np.float64(2.570170727996153e-35)],
        },
        "Q4.xy.-x90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.00019656806735802136), np.float64(-0.0007827645076133012), np.float64(-0.0017481286314022298), np.float64(-0.003075433493065894), np.float64(-0.004740993305903469), np.float64(-0.006715086115597026), np.float64(-0.008962484189190453), np.float64(-0.011443082654818634), np.float64(-0.014112615174095957), np.float64(-0.016923443875973516), np.float64(-0.01982540945567655), np.float64(-0.022766726268686414), np.float64(-0.025694906446793855), np.float64(-0.02855769654535066), np.float64(-0.031304010007227344), np.float64(-0.03388483880363533), np.float64(-0.036254127983561764), np.float64(-0.038369597525461346), np.float64(-0.04019349682524246), np.float64(-0.041693278356691565), np.float64(-0.04284217848284945), np.float64(-0.043619695053746875)] + [-0.044011953267756476] * 2 + [np.float64(-0.043619695053746875), np.float64(-0.04284217848284945), np.float64(-0.041693278356691565), np.float64(-0.040193496825242474), np.float64(-0.03836959752546134), np.float64(-0.03625412798356177), np.float64(-0.033884838803635346), np.float64(-0.03130401000722735), np.float64(-0.028557696545350668), np.float64(-0.025694906446793855), np.float64(-0.022766726268686414), np.float64(-0.01982540945567655), np.float64(-0.01692344387597352), np.float64(-0.014112615174095969), np.float64(-0.011443082654818646), np.float64(-0.008962484189190465), np.float64(-0.006715086115597036), np.float64(-0.004740993305903465), np.float64(-0.0030754334930658987), np.float64(-0.0017481286314022322), np.float64(-0.0007827645076133037), np.float64(-0.00019656806735802383), np.float64(-5.140341455992307e-35)],
        },
        "Q4.xy.-x90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-8.697403212549727e-05), np.float64(-0.00017239601058726192), np.float64(-0.0002547415781559596), np.float64(-0.00033254127622752404), np.float64(-0.00040440676734675916), np.float64(-0.00046905561012211723), np.float64(-0.0005253341444227122), np.float64(-0.0005722380784706871), np.float64(-0.0006089304104517807), np.float64(-0.000634756364832533), np.float64(-0.0006492550768451912), np.float64(-0.0006521678166304087), np.float64(-0.000643442606277714), np.float64(-0.0006232351473725552), np.float64(-0.0005919060424978184), np.float64(-0.0005500143602721934), np.float64(-0.000498307658757429), np.float64(-0.00043770864526701065), np.float64(-0.0003692987106322923), np.float64(-0.00029429863175749166), np.float64(-0.00021404678682691413), np.float64(-0.00012997527191454833), np.float64(-4.358434519569576e-05), np.float64(4.358434519570638e-05), np.float64(0.00012997527191455885), np.float64(0.00021404678682692476), np.float64(0.0002942986317575014), np.float64(0.0003692987106323018), np.float64(0.0004377086452670202), np.float64(0.0004983076587574377), np.float64(0.0005500143602722016), np.float64(0.000591906042497826), np.float64(0.0006232351473725622), np.float64(0.0006434426062777203), np.float64(0.0006521678166304144), np.float64(0.000649255076845196), np.float64(0.0006347563648325371), np.float64(0.0006089304104517844), np.float64(0.0005722380784706901), np.float64(0.0005253341444227147), np.float64(0.0004690556101221191), np.float64(0.0004044067673467602), np.float64(0.00033254127622752507), np.float64(0.0002547415781559603), np.float64(0.0001723960105872624), np.float64(8.697403212549753e-05), np.float64(-4.197407333748157e-19)],
        },
        "Q4.xy.-y90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(8.697403212549731e-05), np.float64(0.00017239601058726209), np.float64(0.0002547415781559599), np.float64(0.0003325412762275246), np.float64(0.00040440676734676003), np.float64(0.0004690556101221185), np.float64(0.0005253341444227138), np.float64(0.0005722380784706891), np.float64(0.0006089304104517833), np.float64(0.0006347563648325361), np.float64(0.0006492550768451948), np.float64(0.000652167816630413), np.float64(0.0006434426062777188), np.float64(0.0006232351473725604), np.float64(0.0005919060424978242), np.float64(0.0005500143602721996), np.float64(0.0004983076587574356), np.float64(0.0004377086452670177), np.float64(0.0003692987106322997), np.float64(0.0002942986317574993), np.float64(0.00021404678682692202), np.float64(0.00012997527191455636), np.float64(4.3584345195703844e-05), np.float64(-4.3584345195698294e-05), np.float64(-0.00012997527191455083), np.float64(-0.00021404678682691687), np.float64(-0.0002942986317574938), np.float64(-0.00036929871063229444), np.float64(-0.00043770864526701314), np.float64(-0.0004983076587574311), np.float64(-0.0005500143602721955), np.float64(-0.0005919060424978203), np.float64(-0.000623235147372557), np.float64(-0.0006434426062777156), np.float64(-0.0006521678166304102), np.float64(-0.0006492550768451924), np.float64(-0.000634756364832534), np.float64(-0.0006089304104517818), np.float64(-0.000572238078470688), np.float64(-0.0005253341444227131), np.float64(-0.00046905561012211783), np.float64(-0.0004044067673467593), np.float64(-0.0003325412762275245), np.float64(-0.00025474157815595996), np.float64(-0.00017239601058726225), np.float64(-8.697403212549749e-05), np.float64(4.197407333748157e-19)],
        },
        "Q4.xy.-y90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.00019656806735802136), np.float64(-0.0007827645076133012), np.float64(-0.0017481286314022298), np.float64(-0.003075433493065894), np.float64(-0.004740993305903469), np.float64(-0.006715086115597026), np.float64(-0.008962484189190453), np.float64(-0.011443082654818634), np.float64(-0.014112615174095957), np.float64(-0.016923443875973516), np.float64(-0.01982540945567655), np.float64(-0.022766726268686414), np.float64(-0.025694906446793855), np.float64(-0.02855769654535066), np.float64(-0.031304010007227344), np.float64(-0.03388483880363533), np.float64(-0.036254127983561764), np.float64(-0.038369597525461346), np.float64(-0.04019349682524246), np.float64(-0.041693278356691565), np.float64(-0.04284217848284945), np.float64(-0.043619695053746875)] + [-0.044011953267756476] * 2 + [np.float64(-0.043619695053746875), np.float64(-0.04284217848284945), np.float64(-0.041693278356691565), np.float64(-0.040193496825242474), np.float64(-0.03836959752546134), np.float64(-0.03625412798356177), np.float64(-0.033884838803635346), np.float64(-0.03130401000722735), np.float64(-0.028557696545350668), np.float64(-0.025694906446793855), np.float64(-0.022766726268686414), np.float64(-0.01982540945567655), np.float64(-0.01692344387597352), np.float64(-0.014112615174095969), np.float64(-0.011443082654818646), np.float64(-0.008962484189190465), np.float64(-0.006715086115597036), np.float64(-0.004740993305903465), np.float64(-0.0030754334930658987), np.float64(-0.0017481286314022322), np.float64(-0.0007827645076133037), np.float64(-0.00019656806735802383), np.float64(2.570170727996153e-35)],
        },
        "Q4.xy.x180_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0003931361347160427), np.float64(0.0015655290152266025), np.float64(0.0034962572628044596), np.float64(0.006150866986131788), np.float64(0.009481986611806938), np.float64(0.013430172231194052), np.float64(0.017924968378380906), np.float64(0.022886165309637267), np.float64(0.028225230348191913), np.float64(0.03384688775194703), np.float64(0.0396508189113531), np.float64(0.04553345253737283), np.float64(0.05138981289358771), np.float64(0.05711539309070132), np.float64(0.06260802001445469), np.float64(0.06776967760727066), np.float64(0.07250825596712353), np.float64(0.07673919505092269), np.float64(0.08038699365048492), np.float64(0.08338655671338313), np.float64(0.0856843569656989), np.float64(0.08723939010749375)] + [0.08802390653551295] * 2 + [np.float64(0.08723939010749375), np.float64(0.0856843569656989), np.float64(0.08338655671338313), np.float64(0.08038699365048495), np.float64(0.07673919505092268), np.float64(0.07250825596712354), np.float64(0.06776967760727069), np.float64(0.0626080200144547), np.float64(0.057115393090701336), np.float64(0.05138981289358771), np.float64(0.04553345253737283), np.float64(0.0396508189113531), np.float64(0.03384688775194704), np.float64(0.028225230348191938), np.float64(0.02288616530963729), np.float64(0.01792496837838093), np.float64(0.013430172231194071), np.float64(0.00948198661180693), np.float64(0.006150866986131797), np.float64(0.0034962572628044644), np.float64(0.0015655290152266075), np.float64(0.00039313613471604766), np.float64(0.0)],
        },
        "Q4.xy.x180_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0001739480642509946), np.float64(0.00034479202117452406), np.float64(0.0005094831563119196), np.float64(0.0006650825524550488), np.float64(0.0008088135346935195), np.float64(0.0009381112202442361), np.float64(0.0010506682888454266), np.float64(0.001144476156941377), np.float64(0.0012178608209035648), np.float64(0.00126951272966507), np.float64(0.0012985101536903871), np.float64(0.0013043356332608231), np.float64(0.0012868852125554344), np.float64(0.0012464702947451174), np.float64(0.0011838120849956444), np.float64(0.001100028720544395), np.float64(0.0009966153175148668), np.float64(0.0008754172905340307), np.float64(0.0007385974212645945), np.float64(0.0005885972635149935), np.float64(0.0004280935736538388), np.float64(0.00025995054382910735), np.float64(8.71686903914023e-05), np.float64(-8.716869039140198e-05), np.float64(-0.000259950543829107), np.float64(-0.000428093573653839), np.float64(-0.0005885972635149927), np.float64(-0.0007385974212645938), np.float64(-0.0008754172905340309), np.float64(-0.0009966153175148666), np.float64(-0.001100028720544395), np.float64(-0.0011838120849956444), np.float64(-0.0012464702947451174), np.float64(-0.0012868852125554344), np.float64(-0.0013043356332608231), np.float64(-0.0012985101536903871), np.float64(-0.00126951272966507), np.float64(-0.0012178608209035653), np.float64(-0.0011444761569413774), np.float64(-0.0010506682888454272), np.float64(-0.0009381112202442365), np.float64(-0.0008088135346935192), np.float64(-0.0006650825524550494), np.float64(-0.0005094831563119201), np.float64(-0.0003447920211745246), np.float64(-0.000173948064250995), np.float64(8.394814667496314e-19)],
        },
        "Q4.xy.y180_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.00017394806425099458), np.float64(-0.00034479202117452395), np.float64(-0.0005094831563119194), np.float64(-0.0006650825524550485), np.float64(-0.000808813534693519), np.float64(-0.0009381112202442352), np.float64(-0.0010506682888454255), np.float64(-0.0011444761569413757), np.float64(-0.001217860820903563), np.float64(-0.001269512729665068), np.float64(-0.0012985101536903848), np.float64(-0.0013043356332608203), np.float64(-0.0012868852125554311), np.float64(-0.001246470294745114), np.float64(-0.0011838120849956405), np.float64(-0.001100028720544391), np.float64(-0.0009966153175148625), np.float64(-0.0008754172905340261), np.float64(-0.0007385974212645896), np.float64(-0.0005885972635149884), np.float64(-0.0004280935736538335), np.float64(-0.000259950543829102), np.float64(-8.71686903913969e-05), np.float64(8.716869039140738e-05), np.float64(0.0002599505438291124), np.float64(0.00042809357365384426), np.float64(0.0005885972635149977), np.float64(0.0007385974212645986), np.float64(0.0008754172905340356), np.float64(0.000996615317514871), np.float64(0.0011000287205443992), np.float64(0.0011838120849956483), np.float64(0.0012464702947451208), np.float64(0.0012868852125554376), np.float64(0.001304335633260826), np.float64(0.0012985101536903895), np.float64(0.0012695127296650723), np.float64(0.001217860820903567), np.float64(0.0011444761569413787), np.float64(0.0010506682888454283), np.float64(0.0009381112202442374), np.float64(0.0008088135346935197), np.float64(0.0006650825524550497), np.float64(0.0005094831563119204), np.float64(0.0003447920211745247), np.float64(0.00017394806425099504), np.float64(-8.394814667496314e-19)],
        },
        "Q4.xy.y180_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0003931361347160427), np.float64(0.0015655290152266025), np.float64(0.0034962572628044596), np.float64(0.006150866986131788), np.float64(0.009481986611806938), np.float64(0.013430172231194052), np.float64(0.017924968378380906), np.float64(0.022886165309637267), np.float64(0.028225230348191913), np.float64(0.03384688775194703), np.float64(0.0396508189113531), np.float64(0.04553345253737283), np.float64(0.05138981289358771), np.float64(0.05711539309070132), np.float64(0.06260802001445469), np.float64(0.06776967760727066), np.float64(0.07250825596712353), np.float64(0.07673919505092269), np.float64(0.08038699365048492), np.float64(0.08338655671338313), np.float64(0.0856843569656989), np.float64(0.08723939010749375)] + [0.08802390653551295] * 2 + [np.float64(0.08723939010749375), np.float64(0.0856843569656989), np.float64(0.08338655671338313), np.float64(0.08038699365048495), np.float64(0.07673919505092268), np.float64(0.07250825596712354), np.float64(0.06776967760727069), np.float64(0.0626080200144547), np.float64(0.057115393090701336), np.float64(0.05138981289358771), np.float64(0.04553345253737283), np.float64(0.0396508189113531), np.float64(0.03384688775194704), np.float64(0.028225230348191938), np.float64(0.02288616530963729), np.float64(0.01792496837838093), np.float64(0.013430172231194071), np.float64(0.00948198661180693), np.float64(0.006150866986131797), np.float64(0.0034962572628044644), np.float64(0.0015655290152266075), np.float64(0.00039313613471604766), np.float64(5.140341455992307e-35)],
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
            "samples": [np.float64(0.0), np.float64(0.00017897456895245642), np.float64(0.0007127044703868862), np.float64(0.001591665281567893), np.float64(0.0028001719259969846), np.float64(0.00431665857397427), np.float64(0.006114063485340359), np.float64(0.00816031192687061), np.float64(0.010418888546649394), np.float64(0.01284948899139008), np.float64(0.015408739138574275), np.float64(0.018050969108695726), np.float64(0.020729028245342018), np.float64(0.0233951265197753), np.float64(0.026001687345127266), np.float64(0.028502196581718944), np.float64(0.03085203258298519), np.float64(0.03300926246981476), np.float64(0.03493539042377146), np.float64(0.036596044645886096), np.float64(0.03796159072222342), np.float64(0.03900766045070081), np.float64(0.03971558669223172)] + [0.04007273648626496] * 2 + [np.float64(0.03971558669223172), np.float64(0.03900766045070081), np.float64(0.03796159072222342), np.float64(0.0365960446458861), np.float64(0.03493539042377145), np.float64(0.03300926246981477), np.float64(0.0308520325829852), np.float64(0.028502196581718948), np.float64(0.02600168734512727), np.float64(0.0233951265197753), np.float64(0.020729028245342018), np.float64(0.018050969108695726), np.float64(0.015408739138574278), np.float64(0.012849488991390092), np.float64(0.010418888546649406), np.float64(0.008160311926870622), np.float64(0.006114063485340368), np.float64(0.004316658573974266), np.float64(0.0028001719259969893), np.float64(0.0015916652815678952), np.float64(0.0007127044703868884), np.float64(0.00017897456895245864), np.float64(0.0)],
        },
        "Q5.xy.x90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-5.279304388528877e-05), np.float64(-0.00010464399465175413), np.float64(-0.0001546275708545967), np.float64(-0.0002018518143923438), np.float64(-0.0002454740075203013), np.float64(-0.00028471571116867186), np.float64(-0.0003188766562061969), np.float64(-0.00034734723975939427), np.float64(-0.0003696194035902764), np.float64(-0.00038529570040764374), np.float64(-0.0003940963863234121), np.float64(-0.0003958644128889225), np.float64(-0.00039056822962822794), np.float64(-0.0003783023470570846), np.float64(-0.0003592856501405586), np.float64(-0.00033385749228563924), np.float64(-0.0003024716395716518), np.float64(-0.00026568817328382206), np.float64(-0.00022416349524947296), np.float64(-0.00017863861433186514), np.float64(-0.00012992592310947767), np.float64(-7.889470071119966e-05), np.float64(-2.6455600509679932e-05), np.float64(2.6455600509679834e-05), np.float64(7.889470071119955e-05), np.float64(0.00012992592310947775), np.float64(0.0001786386143318649), np.float64(0.00022416349524947277), np.float64(0.0002656881732838221), np.float64(0.0003024716395716517), np.float64(0.0003338574922856392), np.float64(0.0003592856501405585), np.float64(0.0003783023470570846), np.float64(0.00039056822962822794), np.float64(0.0003958644128889225), np.float64(0.0003940963863234121), np.float64(0.00038529570040764374), np.float64(0.00036961940359027655), np.float64(0.00034734723975939443), np.float64(0.00031887665620619713), np.float64(0.00028471571116867197), np.float64(0.00024547400752030125), np.float64(0.00020185181439234397), np.float64(0.00015462757085459686), np.float64(0.00010464399465175428), np.float64(5.279304388528889e-05), np.float64(-2.5478169076403773e-19)],
        },
        "Q5.xy.y90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(5.279304388528878e-05), np.float64(0.00010464399465175417), np.float64(0.0001546275708545968), np.float64(0.00020185181439234397), np.float64(0.0002454740075203016), np.float64(0.00028471571116867224), np.float64(0.0003188766562061974), np.float64(0.0003473472397593949), np.float64(0.0003696194035902772), np.float64(0.00038529570040764466), np.float64(0.0003940963863234132), np.float64(0.00039586441288892374), np.float64(0.00039056822962822935), np.float64(0.00037830234705708615), np.float64(0.00035928565014056035), np.float64(0.00033385749228564114), np.float64(0.0003024716395716538), np.float64(0.0002656881732838242), np.float64(0.0002241634952494752), np.float64(0.00017863861433186747), np.float64(0.00012992592310948005), np.float64(7.889470071120208e-05), np.float64(2.6455600509682385e-05), np.float64(-2.645560050967738e-05), np.float64(-7.889470071119712e-05), np.float64(-0.00012992592310947536), np.float64(-0.00017863861433186257), np.float64(-0.00022416349524947052), np.float64(-0.00026568817328382), np.float64(-0.00030247163957164967), np.float64(-0.0003338574922856373), np.float64(-0.0003592856501405568), np.float64(-0.000378302347057083), np.float64(-0.0003905682296282265), np.float64(-0.00039586441288892124), np.float64(-0.000394096386323411), np.float64(-0.0003852957004076428), np.float64(-0.00036961940359027574), np.float64(-0.0003473472397593938), np.float64(-0.00031887665620619664), np.float64(-0.0002847157111686716), np.float64(-0.000245474007520301), np.float64(-0.0002018518143923438), np.float64(-0.00015462757085459676), np.float64(-0.00010464399465175424), np.float64(-5.279304388528888e-05), np.float64(2.5478169076403773e-19)],
        },
        "Q5.xy.y90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00017897456895245642), np.float64(0.0007127044703868862), np.float64(0.001591665281567893), np.float64(0.0028001719259969846), np.float64(0.00431665857397427), np.float64(0.006114063485340359), np.float64(0.00816031192687061), np.float64(0.010418888546649394), np.float64(0.01284948899139008), np.float64(0.015408739138574275), np.float64(0.018050969108695726), np.float64(0.020729028245342018), np.float64(0.0233951265197753), np.float64(0.026001687345127266), np.float64(0.028502196581718944), np.float64(0.03085203258298519), np.float64(0.03300926246981476), np.float64(0.03493539042377146), np.float64(0.036596044645886096), np.float64(0.03796159072222342), np.float64(0.03900766045070081), np.float64(0.03971558669223172)] + [0.04007273648626496] * 2 + [np.float64(0.03971558669223172), np.float64(0.03900766045070081), np.float64(0.03796159072222342), np.float64(0.0365960446458861), np.float64(0.03493539042377145), np.float64(0.03300926246981477), np.float64(0.0308520325829852), np.float64(0.028502196581718948), np.float64(0.02600168734512727), np.float64(0.0233951265197753), np.float64(0.020729028245342018), np.float64(0.018050969108695726), np.float64(0.015408739138574278), np.float64(0.012849488991390092), np.float64(0.010418888546649406), np.float64(0.008160311926870622), np.float64(0.006114063485340368), np.float64(0.004316658573974266), np.float64(0.0028001719259969893), np.float64(0.0015916652815678952), np.float64(0.0007127044703868884), np.float64(0.00017897456895245864), np.float64(-1.560087910377648e-35)],
        },
        "Q5.xy.-x90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.00017897456895245642), np.float64(-0.0007127044703868862), np.float64(-0.001591665281567893), np.float64(-0.0028001719259969846), np.float64(-0.00431665857397427), np.float64(-0.006114063485340359), np.float64(-0.00816031192687061), np.float64(-0.010418888546649394), np.float64(-0.01284948899139008), np.float64(-0.015408739138574275), np.float64(-0.018050969108695726), np.float64(-0.020729028245342018), np.float64(-0.0233951265197753), np.float64(-0.026001687345127266), np.float64(-0.028502196581718944), np.float64(-0.03085203258298519), np.float64(-0.03300926246981476), np.float64(-0.03493539042377146), np.float64(-0.036596044645886096), np.float64(-0.03796159072222342), np.float64(-0.03900766045070081), np.float64(-0.03971558669223172)] + [-0.04007273648626496] * 2 + [np.float64(-0.03971558669223172), np.float64(-0.03900766045070081), np.float64(-0.03796159072222342), np.float64(-0.0365960446458861), np.float64(-0.03493539042377145), np.float64(-0.03300926246981477), np.float64(-0.0308520325829852), np.float64(-0.028502196581718948), np.float64(-0.02600168734512727), np.float64(-0.0233951265197753), np.float64(-0.020729028245342018), np.float64(-0.018050969108695726), np.float64(-0.015408739138574278), np.float64(-0.012849488991390092), np.float64(-0.010418888546649406), np.float64(-0.008160311926870622), np.float64(-0.006114063485340368), np.float64(-0.004316658573974266), np.float64(-0.0028001719259969893), np.float64(-0.0015916652815678952), np.float64(-0.0007127044703868884), np.float64(-0.00017897456895245864), np.float64(3.120175820755296e-35)],
        },
        "Q5.xy.-x90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(5.279304388528879e-05), np.float64(0.00010464399465175421), np.float64(0.0001546275708545969), np.float64(0.00020185181439234416), np.float64(0.00024547400752030185), np.float64(0.0002847157111686726), np.float64(0.0003188766562061979), np.float64(0.00034734723975939557), np.float64(0.00036961940359027796), np.float64(0.00038529570040764564), np.float64(0.0003940963863234143), np.float64(0.00039586441288892504), np.float64(0.0003905682296282308), np.float64(0.0003783023470570878), np.float64(0.0003592856501405621), np.float64(0.00033385749228564303), np.float64(0.00030247163957165585), np.float64(0.00026568817328382634), np.float64(0.00022416349524947743), np.float64(0.0001786386143318698), np.float64(0.00012992592310948244), np.float64(7.889470071120452e-05), np.float64(2.645560050968484e-05), np.float64(-2.6455600509674928e-05), np.float64(-7.889470071119468e-05), np.float64(-0.00012992592310947298), np.float64(-0.00017863861433186024), np.float64(-0.0002241634952494683), np.float64(-0.00026568817328381783), np.float64(-0.0003024716395716476), np.float64(-0.0003338574922856354), np.float64(-0.00035928565014055504), np.float64(-0.0003783023470570814), np.float64(-0.00039056822962822506), np.float64(-0.00039586441288891994), np.float64(-0.00039409638632340987), np.float64(-0.00038529570040764184), np.float64(-0.000369619403590275), np.float64(-0.00034734723975939313), np.float64(-0.00031887665620619615), np.float64(-0.0002847157111686712), np.float64(-0.0002454740075203007), np.float64(-0.00020185181439234362), np.float64(-0.00015462757085459667), np.float64(-0.0001046439946517542), np.float64(-5.279304388528887e-05), np.float64(2.5478169076403773e-19)],
        },
        "Q5.xy.-y90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-5.2793043885288755e-05), np.float64(-0.00010464399465175409), np.float64(-0.0001546275708545966), np.float64(-0.00020185181439234364), np.float64(-0.00024547400752030103), np.float64(-0.0002847157111686715), np.float64(-0.0003188766562061964), np.float64(-0.0003473472397593936), np.float64(-0.0003696194035902756), np.float64(-0.0003852957004076428), np.float64(-0.000394096386323411), np.float64(-0.00039586441288892124), np.float64(-0.0003905682296282265), np.float64(-0.000378302347057083), np.float64(-0.0003592856501405569), np.float64(-0.00033385749228563734), np.float64(-0.0003024716395716498), np.float64(-0.00026568817328381995), np.float64(-0.0002241634952494707), np.float64(-0.0001786386143318628), np.float64(-0.00012992592310947528), np.float64(-7.889470071119723e-05), np.float64(-2.645560050967748e-05), np.float64(2.6455600509682287e-05), np.float64(7.889470071120197e-05), np.float64(0.00012992592310948013), np.float64(0.00017863861433186723), np.float64(0.00022416349524947502), np.float64(0.00026568817328382423), np.float64(0.0003024716395716537), np.float64(0.0003338574922856411), np.float64(0.00035928565014056024), np.float64(0.00037830234705708615), np.float64(0.00039056822962822935), np.float64(0.00039586441288892374), np.float64(0.0003940963863234132), np.float64(0.00038529570040764466), np.float64(0.00036961940359027737), np.float64(0.0003473472397593951), np.float64(0.0003188766562061976), np.float64(0.00028471571116867235), np.float64(0.0002454740075203015), np.float64(0.00020185181439234413), np.float64(0.00015462757085459697), np.float64(0.00010464399465175432), np.float64(5.2793043885288904e-05), np.float64(-2.5478169076403773e-19)],
        },
        "Q5.xy.-y90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.00017897456895245642), np.float64(-0.0007127044703868862), np.float64(-0.001591665281567893), np.float64(-0.0028001719259969846), np.float64(-0.00431665857397427), np.float64(-0.006114063485340359), np.float64(-0.00816031192687061), np.float64(-0.010418888546649394), np.float64(-0.01284948899139008), np.float64(-0.015408739138574275), np.float64(-0.018050969108695726), np.float64(-0.020729028245342018), np.float64(-0.0233951265197753), np.float64(-0.026001687345127266), np.float64(-0.028502196581718944), np.float64(-0.03085203258298519), np.float64(-0.03300926246981476), np.float64(-0.03493539042377146), np.float64(-0.036596044645886096), np.float64(-0.03796159072222342), np.float64(-0.03900766045070081), np.float64(-0.03971558669223172)] + [-0.04007273648626496] * 2 + [np.float64(-0.03971558669223172), np.float64(-0.03900766045070081), np.float64(-0.03796159072222342), np.float64(-0.0365960446458861), np.float64(-0.03493539042377145), np.float64(-0.03300926246981477), np.float64(-0.0308520325829852), np.float64(-0.028502196581718948), np.float64(-0.02600168734512727), np.float64(-0.0233951265197753), np.float64(-0.020729028245342018), np.float64(-0.018050969108695726), np.float64(-0.015408739138574278), np.float64(-0.012849488991390092), np.float64(-0.010418888546649406), np.float64(-0.008160311926870622), np.float64(-0.006114063485340368), np.float64(-0.004316658573974266), np.float64(-0.0028001719259969893), np.float64(-0.0015916652815678952), np.float64(-0.0007127044703868884), np.float64(-0.00017897456895245864), np.float64(-1.560087910377648e-35)],
        },
        "Q5.xy.x180_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00035794913790491284), np.float64(0.0014254089407737724), np.float64(0.003183330563135786), np.float64(0.005600343851993969), np.float64(0.00863331714794854), np.float64(0.012228126970680719), np.float64(0.01632062385374122), np.float64(0.020837777093298787), np.float64(0.02569897798278016), np.float64(0.03081747827714855), np.float64(0.03610193821739145), np.float64(0.041458056490684035), np.float64(0.0467902530395506), np.float64(0.05200337469025453), np.float64(0.05700439316343789), np.float64(0.06170406516597038), np.float64(0.06601852493962952), np.float64(0.06987078084754292), np.float64(0.07319208929177219), np.float64(0.07592318144444685), np.float64(0.07801532090140162), np.float64(0.07943117338446344)] + [0.08014547297252991] * 2 + [np.float64(0.07943117338446344), np.float64(0.07801532090140162), np.float64(0.07592318144444685), np.float64(0.0731920892917722), np.float64(0.0698707808475429), np.float64(0.06601852493962954), np.float64(0.0617040651659704), np.float64(0.057004393163437896), np.float64(0.05200337469025454), np.float64(0.0467902530395506), np.float64(0.041458056490684035), np.float64(0.03610193821739145), np.float64(0.030817478277148556), np.float64(0.025698977982780185), np.float64(0.02083777709329881), np.float64(0.016320623853741244), np.float64(0.012228126970680736), np.float64(0.008633317147948532), np.float64(0.005600343851993979), np.float64(0.0031833305631357904), np.float64(0.0014254089407737768), np.float64(0.0003579491379049173), np.float64(0.0)],
        },
        "Q5.xy.x180_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.00010558608777057754), np.float64(-0.00020928798930350826), np.float64(-0.0003092551417091934), np.float64(-0.0004037036287846876), np.float64(-0.0004909480150406026), np.float64(-0.0005694314223373437), np.float64(-0.0006377533124123938), np.float64(-0.0006946944795187885), np.float64(-0.0007392388071805528), np.float64(-0.0007705914008152875), np.float64(-0.0007881927726468242), np.float64(-0.000791728825777845), np.float64(-0.0007811364592564559), np.float64(-0.0007566046941141692), np.float64(-0.0007185713002811172), np.float64(-0.0006677149845712785), np.float64(-0.0006049432791433036), np.float64(-0.0005313763465676441), np.float64(-0.0004483269904989459), np.float64(-0.0003572772286637303), np.float64(-0.00025985184621895533), np.float64(-0.0001577894014223993), np.float64(-5.2911201019359865e-05), np.float64(5.291120101935967e-05), np.float64(0.0001577894014223991), np.float64(0.0002598518462189555), np.float64(0.0003572772286637298), np.float64(0.00044832699049894553), np.float64(0.0005313763465676442), np.float64(0.0006049432791433033), np.float64(0.0006677149845712784), np.float64(0.000718571300281117), np.float64(0.0007566046941141692), np.float64(0.0007811364592564559), np.float64(0.000791728825777845), np.float64(0.0007881927726468242), np.float64(0.0007705914008152875), np.float64(0.0007392388071805531), np.float64(0.0006946944795187889), np.float64(0.0006377533124123943), np.float64(0.0005694314223373439), np.float64(0.0004909480150406025), np.float64(0.00040370362878468794), np.float64(0.00030925514170919373), np.float64(0.00020928798930350856), np.float64(0.00010558608777057778), np.float64(-5.095633815280755e-19)],
        },
        "Q5.xy.y180_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00010558608777057756), np.float64(0.00020928798930350834), np.float64(0.0003092551417091936), np.float64(0.00040370362878468794), np.float64(0.0004909480150406032), np.float64(0.0005694314223373445), np.float64(0.0006377533124123948), np.float64(0.0006946944795187898), np.float64(0.0007392388071805544), np.float64(0.0007705914008152893), np.float64(0.0007881927726468264), np.float64(0.0007917288257778475), np.float64(0.0007811364592564587), np.float64(0.0007566046941141723), np.float64(0.0007185713002811207), np.float64(0.0006677149845712823), np.float64(0.0006049432791433076), np.float64(0.0005313763465676483), np.float64(0.0004483269904989504), np.float64(0.00035727722866373495), np.float64(0.0002598518462189601), np.float64(0.00015778940142240416), np.float64(5.291120101936477e-05), np.float64(-5.291120101935476e-05), np.float64(-0.00015778940142239424), np.float64(-0.0002598518462189507), np.float64(-0.00035727722866372514), np.float64(-0.00044832699049894104), np.float64(-0.00053137634656764), np.float64(-0.0006049432791432993), np.float64(-0.0006677149845712746), np.float64(-0.0007185713002811135), np.float64(-0.000756604694114166), np.float64(-0.000781136459256453), np.float64(-0.0007917288257778425), np.float64(-0.000788192772646822), np.float64(-0.0007705914008152856), np.float64(-0.0007392388071805515), np.float64(-0.0006946944795187876), np.float64(-0.0006377533124123933), np.float64(-0.0005694314223373432), np.float64(-0.000490948015040602), np.float64(-0.0004037036287846876), np.float64(-0.0003092551417091935), np.float64(-0.00020928798930350848), np.float64(-0.00010558608777057775), np.float64(5.095633815280755e-19)],
        },
        "Q5.xy.y180_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00035794913790491284), np.float64(0.0014254089407737724), np.float64(0.003183330563135786), np.float64(0.005600343851993969), np.float64(0.00863331714794854), np.float64(0.012228126970680719), np.float64(0.01632062385374122), np.float64(0.020837777093298787), np.float64(0.02569897798278016), np.float64(0.03081747827714855), np.float64(0.03610193821739145), np.float64(0.041458056490684035), np.float64(0.0467902530395506), np.float64(0.05200337469025453), np.float64(0.05700439316343789), np.float64(0.06170406516597038), np.float64(0.06601852493962952), np.float64(0.06987078084754292), np.float64(0.07319208929177219), np.float64(0.07592318144444685), np.float64(0.07801532090140162), np.float64(0.07943117338446344)] + [0.08014547297252991] * 2 + [np.float64(0.07943117338446344), np.float64(0.07801532090140162), np.float64(0.07592318144444685), np.float64(0.0731920892917722), np.float64(0.0698707808475429), np.float64(0.06601852493962954), np.float64(0.0617040651659704), np.float64(0.057004393163437896), np.float64(0.05200337469025454), np.float64(0.0467902530395506), np.float64(0.041458056490684035), np.float64(0.03610193821739145), np.float64(0.030817478277148556), np.float64(0.025698977982780185), np.float64(0.02083777709329881), np.float64(0.016320623853741244), np.float64(0.012228126970680736), np.float64(0.008633317147948532), np.float64(0.005600343851993979), np.float64(0.0031833305631357904), np.float64(0.0014254089407737768), np.float64(0.0003579491379049173), np.float64(-3.120175820755296e-35)],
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
            "samples": [np.float64(0.0), np.float64(0.00021163017413745714), np.float64(0.0008427441510787377), np.float64(0.0018820796869539536), np.float64(0.003311089814503097), np.float64(0.005104273814146174), np.float64(0.007229632274928239), np.float64(0.009649238124765955), np.float64(0.012319913439947448), np.float64(0.015193999956203826), np.float64(0.018220209531564117), np.float64(0.02134453938446379), np.float64(0.0245112357746611), np.float64(0.02766378893005254), np.float64(0.030745941464894778), np.float64(0.033702692294186015), np.float64(0.03648127812933081), np.float64(0.039032115040275095), np.float64(0.041309683281912625), np.float64(0.043273339595014754), np.float64(0.04488804248615433), np.float64(0.04612497754398592), np.float64(0.046962071633099)] + [0.04738438678964222] * 2 + [np.float64(0.046962071633099), np.float64(0.04612497754398592), np.float64(0.04488804248615433), np.float64(0.04327333959501476), np.float64(0.04130968328191262), np.float64(0.0390321150402751), np.float64(0.03648127812933082), np.float64(0.033702692294186015), np.float64(0.030745941464894785), np.float64(0.02766378893005254), np.float64(0.0245112357746611), np.float64(0.02134453938446379), np.float64(0.018220209531564117), np.float64(0.01519399995620384), np.float64(0.01231991343994746), np.float64(0.009649238124765968), np.float64(0.007229632274928249), np.float64(0.005104273814146169), np.float64(0.0033110898145031023), np.float64(0.0018820796869539562), np.float64(0.0008427441510787403), np.float64(0.00021163017413745977), np.float64(0.0)],
        },
        "Q6.xy.x90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(6.242563474846706e-05), np.float64(0.00012373728256595697), np.float64(0.00018284083564466678), np.float64(0.00023868158967971765), np.float64(0.00029026306509246215), np.float64(0.00033666478923217205), np.float64(0.00037705872223229675), np.float64(0.0004107240334014993), np.float64(0.0004370599644644191), np.float64(0.0004555965501073285), np.float64(0.00046600300452029), np.float64(0.0004680936242777708), np.float64(0.000461831102220671), np.float64(0.00044732719320346134), np.float64(0.00042484071982615805), np.float64(0.00039477295373889336), np.float64(0.0003576604549398133), np.float64(0.0003141654968491987), np.float64(0.00026506424802459156), np.float64(0.00021123292141449687), np.float64(0.00015363213831755943), np.float64(9.32897860727326e-05), np.float64(3.128267538536161e-05), np.float64(-3.12826753853615e-05), np.float64(-9.32897860727325e-05), np.float64(-0.0001536321383175595), np.float64(-0.00021123292141449657), np.float64(-0.00026506424802459134), np.float64(-0.00031416549684919876), np.float64(-0.0003576604549398132), np.float64(-0.00039477295373889336), np.float64(-0.00042484071982615794), np.float64(-0.00044732719320346134), np.float64(-0.000461831102220671), np.float64(-0.0004680936242777708), np.float64(-0.00046600300452029), np.float64(-0.0004555965501073285), np.float64(-0.0004370599644644192), np.float64(-0.00041072403340149945), np.float64(-0.00037705872223229697), np.float64(-0.00033666478923217216), np.float64(-0.00029026306509246204), np.float64(-0.00023868158967971787), np.float64(-0.00018284083564466694), np.float64(-0.00012373728256595716), np.float64(-6.24256347484672e-05), np.float64(3.0126902329768372e-19)],
        },
        "Q6.xy.y90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-6.242563474846704e-05), np.float64(-0.00012373728256595692), np.float64(-0.00018284083564466667), np.float64(-0.00023868158967971746), np.float64(-0.0002902630650924618), np.float64(-0.0003366647892321716), np.float64(-0.00037705872223229615), np.float64(-0.00041072403340149853), np.float64(-0.00043705996446441816), np.float64(-0.0004555965501073274), np.float64(-0.0004660030045202887), np.float64(-0.0004680936242777693), np.float64(-0.0004618311022206693), np.float64(-0.00044732719320345944), np.float64(-0.000424840719826156), np.float64(-0.00039477295373889113), np.float64(-0.0003576604549398109), np.float64(-0.00031416549684919616), np.float64(-0.0002650642480245889), np.float64(-0.00021123292141449413), np.float64(-0.0001536321383175566), np.float64(-9.328978607272973e-05), np.float64(-3.128267538535871e-05), np.float64(3.12826753853644e-05), np.float64(9.328978607273537e-05), np.float64(0.00015363213831756233), np.float64(0.0002112329214144993), np.float64(0.000265064248024594), np.float64(0.0003141654968492013), np.float64(0.00035766045493981557), np.float64(0.0003947729537388956), np.float64(0.00042484071982616), np.float64(0.00044732719320346323), np.float64(0.0004618311022206727), np.float64(0.0004680936242777723), np.float64(0.0004660030045202913), np.float64(0.00045559655010732965), np.float64(0.0004370599644644201), np.float64(0.0004107240334015002), np.float64(0.00037705872223229756), np.float64(0.0003366647892321726), np.float64(0.00029026306509246237), np.float64(0.00023868158967971806), np.float64(0.00018284083564466705), np.float64(0.00012373728256595722), np.float64(6.242563474846722e-05), np.float64(-3.0126902329768372e-19)],
        },
        "Q6.xy.y90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00021163017413745714), np.float64(0.0008427441510787377), np.float64(0.0018820796869539536), np.float64(0.003311089814503097), np.float64(0.005104273814146174), np.float64(0.007229632274928239), np.float64(0.009649238124765955), np.float64(0.012319913439947448), np.float64(0.015193999956203826), np.float64(0.018220209531564117), np.float64(0.02134453938446379), np.float64(0.0245112357746611), np.float64(0.02766378893005254), np.float64(0.030745941464894778), np.float64(0.033702692294186015), np.float64(0.03648127812933081), np.float64(0.039032115040275095), np.float64(0.041309683281912625), np.float64(0.043273339595014754), np.float64(0.04488804248615433), np.float64(0.04612497754398592), np.float64(0.046962071633099)] + [0.04738438678964222] * 2 + [np.float64(0.046962071633099), np.float64(0.04612497754398592), np.float64(0.04488804248615433), np.float64(0.04327333959501476), np.float64(0.04130968328191262), np.float64(0.0390321150402751), np.float64(0.03648127812933082), np.float64(0.033702692294186015), np.float64(0.030745941464894785), np.float64(0.02766378893005254), np.float64(0.0245112357746611), np.float64(0.02134453938446379), np.float64(0.018220209531564117), np.float64(0.01519399995620384), np.float64(0.01231991343994746), np.float64(0.009649238124765968), np.float64(0.007229632274928249), np.float64(0.005104273814146169), np.float64(0.0033110898145031023), np.float64(0.0018820796869539562), np.float64(0.0008427441510787403), np.float64(0.00021163017413745977), np.float64(1.844740725318789e-35)],
        },
        "Q6.xy.-x90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.00021163017413745714), np.float64(-0.0008427441510787377), np.float64(-0.0018820796869539536), np.float64(-0.003311089814503097), np.float64(-0.005104273814146174), np.float64(-0.007229632274928239), np.float64(-0.009649238124765955), np.float64(-0.012319913439947448), np.float64(-0.015193999956203826), np.float64(-0.018220209531564117), np.float64(-0.02134453938446379), np.float64(-0.0245112357746611), np.float64(-0.02766378893005254), np.float64(-0.030745941464894778), np.float64(-0.033702692294186015), np.float64(-0.03648127812933081), np.float64(-0.039032115040275095), np.float64(-0.041309683281912625), np.float64(-0.043273339595014754), np.float64(-0.04488804248615433), np.float64(-0.04612497754398592), np.float64(-0.046962071633099)] + [-0.04738438678964222] * 2 + [np.float64(-0.046962071633099), np.float64(-0.04612497754398592), np.float64(-0.04488804248615433), np.float64(-0.04327333959501476), np.float64(-0.04130968328191262), np.float64(-0.0390321150402751), np.float64(-0.03648127812933082), np.float64(-0.033702692294186015), np.float64(-0.030745941464894785), np.float64(-0.02766378893005254), np.float64(-0.0245112357746611), np.float64(-0.02134453938446379), np.float64(-0.018220209531564117), np.float64(-0.01519399995620384), np.float64(-0.01231991343994746), np.float64(-0.009649238124765968), np.float64(-0.007229632274928249), np.float64(-0.005104273814146169), np.float64(-0.0033110898145031023), np.float64(-0.0018820796869539562), np.float64(-0.0008427441510787403), np.float64(-0.00021163017413745977), np.float64(-3.689481450637578e-35)],
        },
        "Q6.xy.-x90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-6.242563474846703e-05), np.float64(-0.00012373728256595686), np.float64(-0.00018284083564466653), np.float64(-0.00023868158967971725), np.float64(-0.0002902630650924615), np.float64(-0.0003366647892321712), np.float64(-0.00037705872223229556), np.float64(-0.0004107240334014978), np.float64(-0.00043705996446441724), np.float64(-0.0004555965501073263), np.float64(-0.0004660030045202874), np.float64(-0.0004680936242777678), np.float64(-0.00046183110222066764), np.float64(-0.0004473271932034576), np.float64(-0.00042484071982615393), np.float64(-0.0003947729537388889), np.float64(-0.0003576604549398085), np.float64(-0.00031416549684919366), np.float64(-0.00026506424802458624), np.float64(-0.00021123292141449136), np.float64(-0.0001536321383175538), np.float64(-9.328978607272686e-05), np.float64(-3.128267538535581e-05), np.float64(3.12826753853673e-05), np.float64(9.328978607273824e-05), np.float64(0.00015363213831756515), np.float64(0.00021123292141450207), np.float64(0.00026506424802459665), np.float64(0.0003141654968492038), np.float64(0.00035766045493981796), np.float64(0.0003947729537388978), np.float64(0.00042484071982616206), np.float64(0.0004473271932034651), np.float64(0.00046183110222067437), np.float64(0.0004680936242777738), np.float64(0.0004660030045202926), np.float64(0.00045559655010733073), np.float64(0.00043705996446442104), np.float64(0.00041072403340150097), np.float64(0.00037705872223229816), np.float64(0.000336664789232173), np.float64(0.0002902630650924627), np.float64(0.00023868158967971828), np.float64(0.00018284083564466718), np.float64(0.00012373728256595727), np.float64(6.242563474846723e-05), np.float64(-3.0126902329768372e-19)],
        },
        "Q6.xy.-y90_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(6.242563474846707e-05), np.float64(0.00012373728256595703), np.float64(0.00018284083564466688), np.float64(0.00023868158967971784), np.float64(0.0002902630650924625), np.float64(0.0003366647892321725), np.float64(0.00037705872223229734), np.float64(0.00041072403340150005), np.float64(0.00043705996446442), np.float64(0.00045559655010732965), np.float64(0.0004660030045202913), np.float64(0.0004680936242777723), np.float64(0.0004618311022206727), np.float64(0.00044732719320346323), np.float64(0.0004248407198261601), np.float64(0.0003947729537388956), np.float64(0.0003576604549398157), np.float64(0.00031416549684920125), np.float64(0.0002650642480245942), np.float64(0.0002112329214144996), np.float64(0.00015363213831756225), np.float64(9.328978607273548e-05), np.float64(3.128267538536451e-05), np.float64(-3.12826753853586e-05), np.float64(-9.328978607272962e-05), np.float64(-0.0001536321383175567), np.float64(-0.00021123292141449383), np.float64(-0.0002650642480245887), np.float64(-0.0003141654968491962), np.float64(-0.0003576604549398108), np.float64(-0.00039477295373889113), np.float64(-0.0004248407198261559), np.float64(-0.00044732719320345944), np.float64(-0.0004618311022206693), np.float64(-0.0004680936242777693), np.float64(-0.0004660030045202887), np.float64(-0.0004555965501073274), np.float64(-0.0004370599644644183), np.float64(-0.0004107240334014987), np.float64(-0.00037705872223229637), np.float64(-0.0003366647892321717), np.float64(-0.0002902630650924617), np.float64(-0.00023868158967971768), np.float64(-0.00018284083564466683), np.float64(-0.0001237372825659571), np.float64(-6.242563474846719e-05), np.float64(3.0126902329768372e-19)],
        },
        "Q6.xy.-y90_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.00021163017413745714), np.float64(-0.0008427441510787377), np.float64(-0.0018820796869539536), np.float64(-0.003311089814503097), np.float64(-0.005104273814146174), np.float64(-0.007229632274928239), np.float64(-0.009649238124765955), np.float64(-0.012319913439947448), np.float64(-0.015193999956203826), np.float64(-0.018220209531564117), np.float64(-0.02134453938446379), np.float64(-0.0245112357746611), np.float64(-0.02766378893005254), np.float64(-0.030745941464894778), np.float64(-0.033702692294186015), np.float64(-0.03648127812933081), np.float64(-0.039032115040275095), np.float64(-0.041309683281912625), np.float64(-0.043273339595014754), np.float64(-0.04488804248615433), np.float64(-0.04612497754398592), np.float64(-0.046962071633099)] + [-0.04738438678964222] * 2 + [np.float64(-0.046962071633099), np.float64(-0.04612497754398592), np.float64(-0.04488804248615433), np.float64(-0.04327333959501476), np.float64(-0.04130968328191262), np.float64(-0.0390321150402751), np.float64(-0.03648127812933082), np.float64(-0.033702692294186015), np.float64(-0.030745941464894785), np.float64(-0.02766378893005254), np.float64(-0.0245112357746611), np.float64(-0.02134453938446379), np.float64(-0.018220209531564117), np.float64(-0.01519399995620384), np.float64(-0.01231991343994746), np.float64(-0.009649238124765968), np.float64(-0.007229632274928249), np.float64(-0.005104273814146169), np.float64(-0.0033110898145031023), np.float64(-0.0018820796869539562), np.float64(-0.0008427441510787403), np.float64(-0.00021163017413745977), np.float64(1.844740725318789e-35)],
        },
        "Q6.xy.x180_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0004232603482749143), np.float64(0.0016854883021574754), np.float64(0.0037641593739079072), np.float64(0.006622179629006194), np.float64(0.010208547628292349), np.float64(0.014459264549856478), np.float64(0.01929847624953191), np.float64(0.024639826879894897), np.float64(0.030387999912407652), np.float64(0.036440419063128233), np.float64(0.04268907876892758), np.float64(0.0490224715493222), np.float64(0.05532757786010508), np.float64(0.061491882929789556), np.float64(0.06740538458837203), np.float64(0.07296255625866162), np.float64(0.07806423008055019), np.float64(0.08261936656382525), np.float64(0.08654667919002951), np.float64(0.08977608497230866), np.float64(0.09224995508797185), np.float64(0.093924143266198)] + [0.09476877357928444] * 2 + [np.float64(0.093924143266198), np.float64(0.09224995508797185), np.float64(0.08977608497230866), np.float64(0.08654667919002952), np.float64(0.08261936656382524), np.float64(0.0780642300805502), np.float64(0.07296255625866165), np.float64(0.06740538458837203), np.float64(0.06149188292978957), np.float64(0.05532757786010508), np.float64(0.0490224715493222), np.float64(0.04268907876892758), np.float64(0.036440419063128233), np.float64(0.03038799991240768), np.float64(0.02463982687989492), np.float64(0.019298476249531935), np.float64(0.014459264549856498), np.float64(0.010208547628292338), np.float64(0.0066221796290062045), np.float64(0.0037641593739079124), np.float64(0.0016854883021574806), np.float64(0.00042326034827491955), np.float64(0.0)],
        },
        "Q6.xy.x180_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.00012485126949693412), np.float64(0.00024747456513191394), np.float64(0.00036568167128933355), np.float64(0.0004773631793594353), np.float64(0.0005805261301849243), np.float64(0.0006733295784643441), np.float64(0.0007541174444645935), np.float64(0.0008214480668029986), np.float64(0.0008741199289288382), np.float64(0.000911193100214657), np.float64(0.00093200600904058), np.float64(0.0009361872485555416), np.float64(0.000923662204441342), np.float64(0.0008946543864069227), np.float64(0.0008496814396523161), np.float64(0.0007895459074777867), np.float64(0.0007153209098796266), np.float64(0.0006283309936983974), np.float64(0.0005301284960491831), np.float64(0.00042246584282899373), np.float64(0.00030726427663511886), np.float64(0.0001865795721454652), np.float64(6.256535077072323e-05), np.float64(-6.2565350770723e-05), np.float64(-0.000186579572145465), np.float64(-0.000307264276635119), np.float64(-0.00042246584282899314), np.float64(-0.0005301284960491827), np.float64(-0.0006283309936983975), np.float64(-0.0007153209098796264), np.float64(-0.0007895459074777867), np.float64(-0.0008496814396523159), np.float64(-0.0008946543864069227), np.float64(-0.000923662204441342), np.float64(-0.0009361872485555416), np.float64(-0.00093200600904058), np.float64(-0.000911193100214657), np.float64(-0.0008741199289288384), np.float64(-0.0008214480668029989), np.float64(-0.0007541174444645939), np.float64(-0.0006733295784643443), np.float64(-0.0005805261301849241), np.float64(-0.00047736317935943574), np.float64(-0.0003656816712893339), np.float64(-0.0002474745651319143), np.float64(-0.0001248512694969344), np.float64(6.0253804659536745e-19)],
        },
        "Q6.xy.y180_DragCosine.wf.I": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(-0.0001248512694969341), np.float64(-0.00024747456513191384), np.float64(-0.00036568167128933334), np.float64(-0.00047736317935943493), np.float64(-0.0005805261301849237), np.float64(-0.0006733295784643432), np.float64(-0.0007541174444645923), np.float64(-0.0008214480668029971), np.float64(-0.0008741199289288363), np.float64(-0.0009111931002146547), np.float64(-0.0009320060090405774), np.float64(-0.0009361872485555386), np.float64(-0.0009236622044413386), np.float64(-0.0008946543864069189), np.float64(-0.000849681439652312), np.float64(-0.0007895459074777823), np.float64(-0.0007153209098796218), np.float64(-0.0006283309936983923), np.float64(-0.0005301284960491778), np.float64(-0.00042246584282898826), np.float64(-0.0003072642766351132), np.float64(-0.00018657957214545946), np.float64(-6.256535077071743e-05), np.float64(6.25653507707288e-05), np.float64(0.00018657957214547073), np.float64(0.00030726427663512466), np.float64(0.0004224658428289986), np.float64(0.000530128496049188), np.float64(0.0006283309936984026), np.float64(0.0007153209098796311), np.float64(0.0007895459074777912), np.float64(0.00084968143965232), np.float64(0.0008946543864069265), np.float64(0.0009236622044413454), np.float64(0.0009361872485555446), np.float64(0.0009320060090405826), np.float64(0.0009111931002146593), np.float64(0.0008741199289288402), np.float64(0.0008214480668030004), np.float64(0.0007541174444645951), np.float64(0.0006733295784643452), np.float64(0.0005805261301849247), np.float64(0.0004773631793594361), np.float64(0.0003656816712893341), np.float64(0.00024747456513191443), np.float64(0.00012485126949693444), np.float64(-6.0253804659536745e-19)],
        },
        "Q6.xy.y180_DragCosine.wf.Q": {
            "type": "arbitrary",
            "samples": [np.float64(0.0), np.float64(0.0004232603482749143), np.float64(0.0016854883021574754), np.float64(0.0037641593739079072), np.float64(0.006622179629006194), np.float64(0.010208547628292349), np.float64(0.014459264549856478), np.float64(0.01929847624953191), np.float64(0.024639826879894897), np.float64(0.030387999912407652), np.float64(0.036440419063128233), np.float64(0.04268907876892758), np.float64(0.0490224715493222), np.float64(0.05532757786010508), np.float64(0.061491882929789556), np.float64(0.06740538458837203), np.float64(0.07296255625866162), np.float64(0.07806423008055019), np.float64(0.08261936656382525), np.float64(0.08654667919002951), np.float64(0.08977608497230866), np.float64(0.09224995508797185), np.float64(0.093924143266198)] + [0.09476877357928444] * 2 + [np.float64(0.093924143266198), np.float64(0.09224995508797185), np.float64(0.08977608497230866), np.float64(0.08654667919002952), np.float64(0.08261936656382524), np.float64(0.0780642300805502), np.float64(0.07296255625866165), np.float64(0.06740538458837203), np.float64(0.06149188292978957), np.float64(0.05532757786010508), np.float64(0.0490224715493222), np.float64(0.04268907876892758), np.float64(0.036440419063128233), np.float64(0.03038799991240768), np.float64(0.02463982687989492), np.float64(0.019298476249531935), np.float64(0.014459264549856498), np.float64(0.010208547628292338), np.float64(0.0066221796290062045), np.float64(0.0037641593739079124), np.float64(0.0016854883021574806), np.float64(0.00042326034827491955), np.float64(3.689481450637578e-35)],
        },
        "Q6.xy.probe_pi.wf.I": {
            "type": "constant",
            "sample": 0.005692482416843254,
        },
        "Q6.xy.probe_pi.wf.Q": {
            "type": "constant",
            "sample": 0.0,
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
        "Q6.z.flux_key.wf": {
            "type": "constant",
            "sample": 0.25,
        },
    },
    "digital_waveforms": {
        "ON": {
            "samples": [[1, 0]],
        },
    },
    "integration_weights": {
        "Q1.resonator.readout.iw1": {
            "cosine": [(np.float64(0.7971088773909006), 1500)],
            "sine": [(np.float64(-0.6038356047672397), 1500)],
        },
        "Q1.resonator.readout.iw2": {
            "cosine": [(np.float64(0.6038356047672397), 1500)],
            "sine": [(np.float64(0.7971088773909006), 1500)],
        },
        "Q1.resonator.readout.iw3": {
            "cosine": [(np.float64(-0.6038356047672397), 1500)],
            "sine": [(np.float64(-0.7971088773909006), 1500)],
        },
        "Q2.resonator.readout.iw1": {
            "cosine": [(np.float64(0.22206516427612058), 2000)],
            "sine": [(np.float64(-0.9750318265651741), 2000)],
        },
        "Q2.resonator.readout.iw2": {
            "cosine": [(np.float64(0.9750318265651741), 2000)],
            "sine": [(np.float64(0.22206516427612058), 2000)],
        },
        "Q2.resonator.readout.iw3": {
            "cosine": [(np.float64(-0.9750318265651741), 2000)],
            "sine": [(np.float64(-0.22206516427612058), 2000)],
        },
        "Q3.resonator.readout.iw1": {
            "cosine": [(np.float64(0.17907874550130057), 1700)],
            "sine": [(np.float64(0.983834743699205), 1700)],
        },
        "Q3.resonator.readout.iw2": {
            "cosine": [(np.float64(-0.983834743699205), 1700)],
            "sine": [(np.float64(0.17907874550130057), 1700)],
        },
        "Q3.resonator.readout.iw3": {
            "cosine": [(np.float64(0.983834743699205), 1700)],
            "sine": [(np.float64(-0.17907874550130057), 1700)],
        },
        "Q4.resonator.readout.iw1": {
            "cosine": [(np.float64(-0.9903473443733681), 2000)],
            "sine": [(np.float64(-0.1386078550898808), 2000)],
        },
        "Q4.resonator.readout.iw2": {
            "cosine": [(np.float64(0.1386078550898808), 2000)],
            "sine": [(np.float64(-0.9903473443733681), 2000)],
        },
        "Q4.resonator.readout.iw3": {
            "cosine": [(np.float64(-0.1386078550898808), 2000)],
            "sine": [(np.float64(0.9903473443733681), 2000)],
        },
        "Q5.resonator.readout.iw1": {
            "cosine": [(np.float64(0.8825715021323098), 2000)],
            "sine": [(np.float64(-0.47017820411405525), 2000)],
        },
        "Q5.resonator.readout.iw2": {
            "cosine": [(np.float64(0.47017820411405525), 2000)],
            "sine": [(np.float64(0.8825715021323098), 2000)],
        },
        "Q5.resonator.readout.iw3": {
            "cosine": [(np.float64(-0.47017820411405525), 2000)],
            "sine": [(np.float64(-0.8825715021323098), 2000)],
        },
        "Q6.resonator.readout.iw1": {
            "cosine": [(np.float64(0.07197679335986187), 2000)],
            "sine": [(np.float64(0.9974063069870933), 2000)],
        },
        "Q6.resonator.readout.iw2": {
            "cosine": [(np.float64(-0.9974063069870933), 2000)],
            "sine": [(np.float64(0.07197679335986187), 2000)],
        },
        "Q6.resonator.readout.iw3": {
            "cosine": [(np.float64(0.9974063069870933), 2000)],
            "sine": [(np.float64(-0.07197679335986187), 2000)],
        },
    },
    "mixers": {},
    "oscillators": {},
}

loaded_config = None

