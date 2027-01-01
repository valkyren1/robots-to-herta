# X-EX01 v16_hc MAIN board (power + MCU). Single source of truth for sch / pcb / BOM.
# Based on v15b parts.py; power stage per PLAN.md Option A; encoder moved to separate board (RS-422 SSI link).
R0603='Resistor_SMD:R_0603_1608Metric'; C0603='Capacitor_SMD:C_0603_1608Metric'
C0805='Capacitor_SMD:C_0805_2012Metric'; C1210='Capacitor_SMD:C_1210_3225Metric'
P=[]
def add(ref,val,fp,lcsc,pads,desc='',dnp=False): P.append(dict(ref=ref,val=val,fp=fp,lcsc=lcsc,pads=pads,desc=desc,dnp=dnp))
G='GND'; V3='+3V3'; V12='+12V'; VB='VBUS'
# --- MCU (v15b pin map; ENC_* to RS-422 transceivers; v16: BRK_IN moved PB12(pin25)->PB6(pin42, TIM4_CH1) for routing)
mcu={1:V3,5:'OSC_IN',6:'OSC_OUT',7:'NRST',8:G,9:V3,10:'VBUS_SENSE',11:'NTC_SENSE',12:'BRD_NTC',
     4:'MUX_S0',13:'MUX_COM',14:'ISENSE_B',15:'OPA_B_N',16:'OPA_A_N',17:'OPA_B_P',18:'OPA_A_P',19:'ISENSE_A',
     21:'UART_TX',22:'UART_RX',23:G,24:V3,26:'LIN_A',27:'LIN_B',28:'LIN_C',29:'HIN_A',30:'HIN_B',31:'HIN_C',32:'MUX_S1',
     34:'SWDIO',35:G,36:V3,37:'SWCLK',38:'ENC_CS',39:'ENC_CLK',40:'ENC_DO',42:'BRK_IN',44:G,45:'CAN_RX',46:'CAN_TX',47:G,48:V3}
add('U1','CH32V203C8T6','Package_QFP:LQFP-48_7x7mm_P0.5mm','C3001172',mcu,'MCU RISC-V 144MHz, 2x OPA')
add('Y1','8MHz 20pF','Crystal:Crystal_SMD_3225-4Pin_3.2x2.5mm','C2682774',{1:'OSC_IN',2:G,3:'OSC_OUT',4:G})
add('C1','33pF',C0603,'C1663',{1:'OSC_IN',2:G}); add('C2','33pF',C0603,'C1663',{1:'OSC_OUT',2:G})
for r in ['C3','C4','C5','C6']: add(r,'100nF',C0603,'C14663',{1:V3,2:G})
add('C7','100nF',C0603,'C14663',{1:'NRST',2:G})
# --- CAN
add('U3','SN65HVD230DR','Package_SO:SOIC-8_3.9x4.9mm_P1.27mm','C12084',{1:'CAN_TX',2:G,3:V3,4:'CAN_RX',6:'CANL',7:'CANH',8:G})
add('C9','100nF',C0603,'C14663',{1:V3,2:G})
add('R1','120R',R0603,'C22787',{1:'CANH',2:'CAN_TERM'})
add('JP1','TERM','Jumper:SolderJumper-2_P1.3mm_Open_RoundedPad1.0x1.5mm','',{1:'CAN_TERM',2:'CANL'})
GH='Connector_JST:JST_GH_SM04B-GHS-TB_1x04-1MP_P1.25mm_Horizontal'
add('J1','CAN GH1.25-4P',GH,'C2845399',{1:'CANH',2:'CANL',3:G,4:G})
add('J2','CAN GH1.25-4P',GH,'C2845399',{1:'CANH',2:'CANL',3:G,4:G})
add('J3','AUX FAN+/NTC GH1.25-4P',GH,'C2845399',{1:V12,2:G,3:'NTC_SENSE',4:G})
add('J4','SWD GH1.25-4P',GH,'C2845399',{1:V3,2:'SWDIO',3:'SWCLK',4:G})
# --- encoder link: RS-422 SSI to separate MT6701 board (GH 8P, locking). Pairs: CLK, CS (main drives), DO (main receives)
add('J12','ENC GH1.25-8P','Connector_JST:JST_GH_SM08B-GHS-TB_1x08-1MP_P1.25mm_Horizontal','C2829257',
    {1:'ENC_12V',2:G,3:'CLK_P',4:'CLK_N',5:'CS_P',6:'CS_N',7:'DO_P',8:'DO_N'},'encoder cable: 12V, GND, CLK+/-, CS+/-, DO+/-')
SO8='Package_SO:SOIC-8_3.9x4.9mm_P1.27mm'
add('U11','SP3490EN-L/TR',SO8,'C26735',{1:V3,2:'ENC_DO',3:'ENC_CLK',4:G,5:'CLK_P',6:'CLK_N',7:'DO_N',8:'DO_P'},'RS-422 full duplex: drives CLK, receives DO')
add('U12','SP3490EN-L/TR',SO8,'C26735',{1:V3,3:'ENC_CS',4:G,5:'CS_P',6:'CS_N',7:G,8:V3},'RS-422: drives CS (receiver unused, A=3V3 B=GND)')
add('C26','100nF',C0603,'C14663',{1:V3,2:G}); add('C27','100nF',C0603,'C14663',{1:V3,2:G})
add('R26','120R',R0603,'C22787',{1:'DO_P',2:'DO_N'},'DO line termination (receiver end)')
TV='Package_TO_SOT_SMD:SOT-23'
add('D5','PSM712',TV,'C32677',{1:'CLK_P',2:'CLK_N',3:G},'RS-485/422 TVS -7/+12V')
add('D6','PSM712',TV,'C32677',{1:'CS_P',2:'CS_N',3:G},'RS-485/422 TVS -7/+12V')
add('D7','PSM712',TV,'C32677',{1:'DO_P',2:'DO_N',3:G},'RS-485/422 TVS -7/+12V')
add('FB1','600R@100MHz','Inductor_SMD:L_0603_1608Metric','C1002',{1:V12,2:'ENC_12V'},'encoder supply filter')
add('C28','1uF 50V',C0603,'C90540',{1:'ENC_12V',2:G})
# --- power supply
add('D1','SMCJ58A','Diode_SMD:D_SMC','C151899',{1:VB,2:G},'bus TVS 1.5kW (v16: SMB->SMC)')
add('U4','XL7005A','Package_SO:SOIC-8-1EP_3.9x4.9mm_P1.27mm_EP2.41x3.3mm','C50848',{1:VB,2:'SW12',3:'FB12',4:G,5:G,6:G,7:G,8:G,9:G},'80V 0.4A buck -> 12V')
add('C8','1uF 100V','Capacitor_SMD:C_0805_2012Metric','C53084537' if False else 'C5370002',{1:VB,2:G},'XL7005A input decoupling')
add('L1','100uH 0.7A','Inductor_SMD:L_Sunlord_SWPA4030S','C2849478',{1:'SW12',2:V12})
add('D2','SS110','Diode_SMD:D_SOD-123F','C2909969',{1:'SW12',2:G})
add('R2','10k',R0603,'C25804',{1:V12,2:'FB12'}); add('R3','1.2k',R0603,'C22765',{1:'FB12',2:G})
add('C15','22uF 25V',C0805,'C45783',{1:V12,2:G}); add('C16','22uF 25V',C0805,'C45783',{1:V12,2:G})
add('U5','AMS1117-3.3','Package_TO_SOT_SMD:SOT-223-3_TabPin2','C6186',{1:G,2:V3,3:V12})
add('C17','22uF 25V',C0805,'C45783',{1:V3,2:G})
# --- DC link: 8x 80V 100uF polymer + 12x 100V 10uF 1210 (4 per leg at the HS drains)
for i in range(8): add(f'C{40+i}','80V 100uF polymer','Capacitor_SMD:CP_Elec_10x12.5','C53120969',{1:VB,2:G},'DC-link polymer 35mR 2.9A@100k')
for i in range(12): add(f'C{60+i}','10uF 100V X7R',C1210,'C5156756',{1:VB,2:G},'DC-link MLCC at HS drain')
# --- gate drive: 3x EG3112 (VB8 HO7 VS6 LO5 / VCC1 HIN2 LIN3 GND4), LIN active-HIGH (firmware change vs EG2133)
FET='Package_TO_SOT_SMD:Infineon_PG-HSOF-8-1_ThermalVias'
LEG={'A':dict(u='U6',qh='Q1',ql='Q2',src='SH_A',rg=('R4','R5'),rp=('R30','R31'),cb='C18',cv='C21',db='D8'),
     'B':dict(u='U7',qh='Q3',ql='Q4',src='SH_B',rg=('R6','R7'),rp=('R32','R33'),cb='C19',cv='C22',db='D9'),
     'C':dict(u='U10',qh='Q5',ql='Q6',src=G,rg=('R8','R9'),rp=('R34','R35'),cb='C20',cv='C23',db='D10')}
for ph,L in LEG.items():
    add(L['u'],'EG3112',SO8,'C111908',{1:V12,2:'HIN_'+ph,3:'LIN_'+ph,4:G,5:'LO_'+ph,6:'PH_'+ph,7:'HO_'+ph,8:'VB_'+ph},'half-bridge driver 2A/2.5A, interlock + 100ns DT, LIN active-high')
    add(L['cv'],'1uF 50V',C0603,'C90540',{1:V12,2:G},'driver VCC decoupling')
    add(L['cb'],'2.2uF 25V',C0603,'C45336895',{1:'VB_'+ph,2:'PH_'+ph},'bootstrap cap')
    add(L['db'],'BAT41ZFILM','Diode_SMD:D_SOD-123','C222251',{1:'VB_'+ph,2:V12},'bootstrap diode 100V Schottky (as moteus r4.11 BAT41)')
    add(L['rg'][0],'3.3R',R0603,'C22979',{1:'HO_'+ph,2:'GH_'+ph}); add(L['rg'][1],'3.3R',R0603,'C22979',{1:'LO_'+ph,2:'GL_'+ph})
    add(L['rp'][0],'10k',R0603,'C25804',{1:'GH_'+ph,2:'PH_'+ph},'HS gate pulldown'); add(L['rp'][1],'10k',R0603,'C25804',{1:'GL_'+ph,2:L['src']},'LS gate pulldown')
    add(L['qh'],'IPT015N10N5',FET,'C108964',{1:'GH_'+ph,2:'PH_'+ph,3:VB},'100V 1.5mohm TOLL HS')
    add(L['ql'],'IPT015N10N5',FET,'C108964',{1:'GL_'+ph,2:L['src'],3:'PH_'+ph},'100V 1.5mohm TOLL LS')
# --- current sense: 1 mOhm 3920 Kelvin shunts (pads 3/4 = sense, net-tied), CH32V203 OPA gain 19.7, offset 1.654V, 19.2 mV/A, +/-80A
KS='foc_v16:R_3920_Kelvin'
add('RS1','1mR 5W 3920',KS,'C558628',{1:'SH_A',2:G,3:'ISP_A',4:'ISN_A'},'HoLRS3920-5W-1mR-1%, Kelvin')
add('RS2','1mR 5W 3920',KS,'C558628',{1:'SH_B',2:G,3:'ISP_B',4:'ISN_B'},'HoLRS3920-5W-1mR-1%, Kelvin')
for ph,(ra,rb,rc,rd,cf) in {'A':('R10','R11','R12','R13','C29'),'B':('R14','R15','R16','R17','C30')}.items():
    add(ra,'1k',R0603,'C21190',{1:'ISP_'+ph,2:'OPA_%s_P'%ph}); add(rb,'38.3k',R0603,'C23034',{1:V3,2:'OPA_%s_P'%ph})
    add(rc,'18.7k',R0603,'C22893',{1:'ISENSE_'+ph,2:'OPA_%s_N'%ph}); add(rd,'1k',R0603,'C21190',{1:'OPA_%s_N'%ph,2:'ISN_'+ph},'gain-set R returns to shunt Kelvin GND')
    add(cf,'1nF',C0603,'C100040',{1:'OPA_%s_P'%ph,2:'ISN_'+ph},'input RC 1k/1nF ~160kHz (moteus/ODrive style)')
# --- sensing misc
add('R18','100k',R0603,'C25803',{1:VB,2:'VBUS_SENSE'}); add('R19','5.1k',R0603,'C23186',{1:'VBUS_SENSE',2:G})
add('RT1','NTC 10k B3380',R0603,'C13564',{1:'BRD_NTC',2:G},'leg A FETs temp')
add('R20','10k',R0603,'C25804',{1:V3,2:'BRD_NTC'}); add('R21','10k',R0603,'C25804',{1:V3,2:'NTC_SENSE'})
add('U8','74HC4051PW',"Package_SO:TSSOP-16_4.4x5mm_P0.65mm",'C5645',{1:G,2:G,3:'MUX_COM',4:G,5:G,6:G,7:G,8:G,9:G,10:'MUX_S1',11:'MUX_S0',12:G,13:'NTC_B',14:'NTC_C',15:'NTC_P',16:V3},'8:1 analog mux')
add('R22','10k',R0603,'C25804',{1:V3,2:'MUX_COM'}); add('C24','100nF',C0603,'C14663',{1:G,2:'MUX_COM'})
add('C25','100nF',C0603,'C14663',{1:V3,2:G},'U8 decoupling')
add('RT2','NTC 10k B3380',R0603,'C13564',{1:'NTC_B',2:G},'leg B FETs temp')
add('RT3','NTC 10k B3380',R0603,'C13564',{1:'NTC_C',2:G},'leg C FETs temp')
add('RT4','NTC 10k B3380',R0603,'C13564',{1:'NTC_P',2:G},'shunt / DC-link / brake area temp')
# --- wire pads / test pads / holes
add('J5','VBUS +','foc_v16:WirePad_SMD_8x6','',{1:VB},'battery + 10AWG SMD pad 8x6 (rev2, tented via array)'); add('J6','GND -','foc_v16:WirePad_SMD_8x6','',{1:G},'battery - 10AWG SMD pad 8x6 (rev2, tented via array)')
for r,n,fp in [('J7','PH_A','foc_v16:WirePad_SMD_3.9x6.6'),('J8','PH_B','foc_v16:WirePad_SMD_5x5.6'),('J9','PH_C','foc_v16:WirePad_SMD_5x5.6')]: add(r,n,fp,'',{1:n},'motor phase 12AWG SMD pad (rev2)')
add('TP1','UART_TX','TestPoint:TestPoint_Pad_1.0x1.0mm','',{1:'UART_TX'}); add('TP2','UART_RX','TestPoint:TestPoint_Pad_1.0x1.0mm','',{1:'UART_RX'})
for r,n in [('TP3','VBUS'),('TP4','+12V'),('TP5','+3V3'),('TP6','GND'),('TP7','ISENSE_A'),('TP8','ISENSE_B')]: add(r,n,'TestPoint:TestPoint_Pad_D1.5mm','',{1:n},'test pad')
for r in ['H1','H2','H3','H4','H5']: add(r,'M3','MountingHole:MountingHole_3.2mm_M3','',{})
# --- brake chopper (DNP, re-rated ~30A): IPT015N10N5 + SS510C + UCC27517
BS='BRK_SW'
add('J10','BR+','foc_v16:WirePad_SMD_5x7','',{1:VB},'brake resistor + (VBUS), 12AWG SMD pad (rev2)'); add('J11','BR-','foc_v16:WirePad_SMD_6.5x5','',{1:BS},'brake resistor - (chopper drain), 12AWG SMD pad (rev2)')
add('Q9','IPT015N10N5',FET,'C108964',{1:'BRK_G',2:G,3:BS},'brake chopper low-side FET 100V 1.5mohm (DNP)',dnp=True)
add('D4','SS510C','Diode_SMD:D_SMC','C19229',{1:VB,2:BS},'brake resistor freewheel Schottky 100V 5A (DNP)',dnp=True)
add('U9','UCC27517DBVR','Package_TO_SOT_SMD:SOT-23-5','C99395',{1:V12,2:G,3:'BRK_IN',4:G,5:'BRK_DRV'},'brake gate driver (DNP)',dnp=True)
add('R23','3.3R',R0603,'C22979',{1:'BRK_DRV',2:'BRK_G'},'brake gate resistor (DNP)',dnp=True)
add('R24','10k',R0603,'C25804',{1:'BRK_G',2:G},'brake gate pulldown (DNP)',dnp=True)
add('R25','10k',R0603,'C25804',{1:'BRK_IN',2:G},'brake input pulldown (DNP)',dnp=True)
add('C31','1uF 50V',C0603,'C90540',{1:V12,2:G},'U9 VDD decoupling (DNP)',dnp=True)
POWER_NETS=[VB,G,'PH_A','PH_B','PH_C','SH_A','SH_B',BS]
