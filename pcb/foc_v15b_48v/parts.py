# v14 FOC driver (v13 + power ring, reverse-polarity protection, input tab, test pads): parts + netlist (single source of truth for sch, pcb, BOM)
R0603='Resistor_SMD:R_0603_1608Metric'; C0603='Capacitor_SMD:C_0603_1608Metric'
C0805='Capacitor_SMD:C_0805_2012Metric'; C1210='Capacitor_SMD:C_1210_3225Metric'
P=[]  # (ref, value, footprint, lcsc, {pad: net}, desc)
def add(ref,val,fp,lcsc,pads,desc='',dnp=False): P.append(dict(ref=ref,val=val,fp=fp,lcsc=lcsc,pads=pads,desc=desc,dnp=dnp))
G='GND'; V3='+3V3'; V12='+12V'; VB='VBUS'
# --- MCU
mcu={1:V3,5:'OSC_IN',6:'OSC_OUT',7:'NRST',8:G,9:V3,10:'VBUS_SENSE',11:'NTC_SENSE',12:'BRD_NTC',
     4:'MUX_S0',13:'MUX_COM',14:'ISENSE_B',15:'OPA_B_N',16:'OPA_A_N',17:'OPA_B_P',18:'OPA_A_P',19:'ISENSE_A',
     21:'UART_TX',22:'UART_RX',23:G,24:V3,26:'LIN_A',27:'LIN_B',28:'LIN_C',29:'HIN_A',30:'HIN_B',31:'HIN_C',32:'MUX_S1',
     34:'SWDIO',35:G,36:V3,37:'SWCLK',38:'ENC_CS',39:'ENC_CLK',40:'ENC_DO',25:'BRK_IN',44:G,45:'CAN_RX',46:'CAN_TX',47:G,48:V3}
add('U1','CH32V203C8T6','Package_QFP:LQFP-48_7x7mm_P0.5mm','C3001172',mcu,'MCU RISC-V 144MHz, 2x OPA')
add('Y1','8MHz 20pF','Crystal:Crystal_SMD_3225-4Pin_3.2x2.5mm','C2682774',{1:'OSC_IN',2:G,3:'OSC_OUT',4:G})
add('C1','33pF',C0603,'C1663',{1:'OSC_IN',2:G}); add('C2','33pF',C0603,'C1663',{1:'OSC_OUT',2:G})
for r in ['C3','C4','C5','C6']: add(r,'100nF',C0603,'C14663',{1:V3,2:G})
add('C7','100nF',C0603,'C14663',{1:'NRST',2:G})
# --- encoder / CAN
add('U2','MT6701CT-STD','Package_SO:SOIC-8_3.9x4.9mm_P1.27mm','C5451785',{1:V3,2:V3,4:G,6:'ENC_DO',7:'ENC_CLK',8:'ENC_CS'},'magnetic encoder, board centre')
add('C8','100nF',C0603,'C14663',{1:V3,2:G})
add('U3','SN65HVD230DR','Package_SO:SOIC-8_3.9x4.9mm_P1.27mm','C12084',{1:'CAN_TX',2:G,3:V3,4:'CAN_RX',6:'CANL',7:'CANH',8:G})
add('C9','100nF',C0603,'C14663',{1:V3,2:G})
add('R1','120R',R0603,'C22787',{1:'CANH',2:'CAN_TERM'})
add('JP1','TERM','Jumper:SolderJumper-2_P1.3mm_Open_RoundedPad1.0x1.5mm','',{1:'CAN_TERM',2:'CANL'})
GH='Connector_JST:JST_GH_SM04B-GHS-TB_1x04-1MP_P1.25mm_Horizontal'
add('J1','CAN GH1.25-4P',GH,'C2845399',{1:'CANH',2:'CANL',3:G,4:G})
add('J2','CAN GH1.25-4P',GH,'C2845399',{1:'CANH',2:'CANL',3:G,4:G})
add('J3','AUX FAN+/NTC GH1.25-4P',GH,'C2845399',{1:V12,2:G,3:'NTC_SENSE',4:G})
add('J4','SWD GH1.25-4P',GH,'C2845399',{1:V3,2:'SWDIO',3:'SWCLK',4:G})
# --- power supply
add('D1','SMBJ58A','Diode_SMD:D_SMB','C151910',{1:VB,2:G},'bus TVS (v15 48V: BORN SMBJ58A, Vrwm 58V, Vbr 64.4-71.2V, Vc 93.6V@6.5A)')
# --- v14 reverse-polarity protection: LM74502 charge-pump driver + 2x N-FET (source=VIN side, drain=VBUS); conducts both ways once on (regen OK)
VI='VIN'
for r in ['C10','C11','C12','C13','C14']: add(r,'10uF 100V X7R',C1210,'C5156756',{1:VB,2:G})
add('U4','XL7005A','Package_SO:SOIC-8-1EP_3.9x4.9mm_P1.27mm_EP2.41x3.3mm','C50848',{1:VB,2:'SW12',3:'FB12',4:G,5:G,6:G,7:G,8:G,9:G},'80V 0.4A buck -> 12V')
add('L1','100uH 0.7A','Inductor_SMD:L_Sunlord_SWPA4030S','C2849478',{1:'SW12',2:V12})
add('D2','SS110','Diode_SMD:D_SOD-123F','C2909969',{1:'SW12',2:G})
add('R2','10k',R0603,'C25804',{1:V12,2:'FB12'}); add('R3','1.2k',R0603,'C22765',{1:'FB12',2:G})
add('C15','22uF 25V',C0805,'C45783',{1:V12,2:G}); add('C16','22uF 25V',C0805,'C45783',{1:V12,2:G})
add('U5','AMS1117-3.3','Package_TO_SOT_SMD:SOT-223-3_TabPin2','C6186',{1:G,2:V3,3:V12})
add('C17','22uF 25V',C0805,'C45783',{1:V3,2:G})
# --- gate driver
eg={1:'HIN_A',2:'HIN_B',3:'HIN_C',4:'LIN_A',5:'LIN_B',6:'LIN_C',7:V12,8:G,9:'LO_C',10:'LO_B',11:'LO_A',
    12:'PH_C',13:'HO_C',14:'VB_C',15:'PH_B',16:'HO_B',17:'VB_B',18:'PH_A',19:'HO_A',20:'VB_A'}
add('U6','EG2133','Package_SO:TSSOP-20_4.4x6.5mm_P0.65mm','C190343',eg,'3-phase half-bridge driver (LIN active-low)')
add('D3','BAW56S','Package_TO_SOT_SMD:SOT-363_SC-70-6','C426776',{1:'VB_A',2:'VB_B',3:V12,4:'VB_C',6:V12},'bootstrap diodes (3 of 4 used)')
for ph,r in zip('ABC',['C18','C19','C20']): add(r,'1uF 50V',C0603,'C90540',{1:'VB_'+ph,2:'PH_'+ph})
rg={'A':('R4','R5'),'B':('R6','R7'),'C':('R8','R9')}
for ph,(rh,rl) in rg.items():
    add(rh,'10R',R0603,'C22859',{1:'HO_'+ph,2:'GH_'+ph}); add(rl,'10R',R0603,'C22859',{1:'LO_'+ph,2:'GL_'+ph})
# --- bridge
FET='Package_TO_SOT_SMD:TDSON-8-1'
qs={'A':('Q1','Q2','SH_A'),'B':('Q3','Q4','SH_B'),'C':('Q5','Q6',G)}
for ph,(qh,ql,src) in qs.items():
    add(qh,'JMSL1006AG-13',FET,'C2890417',{1:'PH_'+ph,2:'PH_'+ph,3:'PH_'+ph,4:'GH_'+ph,5:VB},'100V 4.7mohm PDFN5x6 HS')
    add(ql,'JMSL1006AG-13',FET,'C2890417',{1:src,2:src,3:src,4:'GL_'+ph,5:'PH_'+ph},'100V 4.7mohm PDFN5x6 LS')
add('RS1','2mR 3W',  'Resistor_SMD:R_2512_6332Metric','C459679',{1:'SH_A',2:G})
add('RS2','2mR 3W',  'Resistor_SMD:R_2512_6332Metric','C459679',{1:'SH_B',2:G})
# --- current sense networks (CH32V203 internal OPA1/OPA2, gain 21, offset ~1.73V)
add('R10','1k',R0603,'C21190',{1:'SH_A',2:'OPA_A_P'}); add('R11','39k',R0603,'C23153',{1:V3,2:'OPA_A_P'})
add('R12','20k',R0603,'C4184',{1:'ISENSE_A',2:'OPA_A_N'}); add('R13','1k',R0603,'C21190',{1:'OPA_A_N',2:G})
add('R14','1k',R0603,'C21190',{1:'SH_B',2:'OPA_B_P'}); add('R15','39k',R0603,'C23153',{1:V3,2:'OPA_B_P'})
add('R16','20k',R0603,'C4184',{1:'ISENSE_B',2:'OPA_B_N'}); add('R17','1k',R0603,'C21190',{1:'OPA_B_N',2:G})
# --- sensing misc
add('R18','100k',R0603,'C25803',{1:VB,2:'VBUS_SENSE'}); add('R19','5.1k',R0603,'C23186',{1:'VBUS_SENSE',2:G})
add('RT1','NTC 10k B3380',R0603,'C13564',{1:'BRD_NTC',2:G},'board temp, between FETs')
add('R20','10k',R0603,'C25804',{1:V3,2:'BRD_NTC'}); add('R21','10k',R0603,'C25804',{1:V3,2:'NTC_SENSE'})
# --- v14 Task C: 74HC4051 analog mux on PA3 (ADC_IN3) for 3 extra NTCs. S2 strapped to GND -> 4 used channels
#     Y0 NTC_B (phase B FETs), Y1 NTC_C (phase C FETs), Y2 NTC_P (reverse-polarity FETs Q7/Q8), Y3 GND (Ron calibration), Y4-Y7 GND
#     shared 10k pull-up at COM (R22) + 100nF COM filter (C24); S0=PC15 (pin4), S1=PA11 (pin32)
add('U8','74HC4051PW',"Package_SO:TSSOP-16_4.4x5mm_P0.65mm",'C5645',{1:G,2:G,3:'MUX_COM',4:G,5:G,6:G,7:G,8:G,9:G,10:'MUX_S1',11:'MUX_S0',12:G,13:'NTC_B',14:'NTC_C',15:'NTC_P',16:V3},'8:1 analog mux, E/VEE/S2/unused Y -> GND')
add('R22','10k',R0603,'C25804',{1:V3,2:'MUX_COM'},'shared NTC pull-up at mux COM')
add('C23','100nF',C0603,'C14663',{1:V3,2:G},'U8 VCC decoupling')
add('C24','100nF',C0603,'C14663',{1:G,2:'MUX_COM'},'mux COM / ADC filter')
add('RT2','NTC 10k B3380',R0603,'C13564',{1:'NTC_B',2:G},'phase B FETs (Q3/Q4) temp')
add('RT3','NTC 10k B3380',R0603,'C13564',{1:'NTC_C',2:G},'phase C FETs (Q5/Q6) temp')
add('RT4','NTC 10k B3380',R0603,'C13564',{1:'NTC_P',2:G},'input/brake area temp (J5/J6 wire pads + brake FET Q9); v15b')
# --- non-BOM: wire pads, test pads, holes
add('J5','VBUS +','WIREPAD23','',{1:VB},'battery + (12/14AWG wire pad, 2.3mm drill); v15b: direct to VBUS, no reverse-polarity FETs'); add('J6','GND -','WIREPAD23','',{1:G},'input - (12/14AWG wire pad, 2.3mm drill)')
for r,n in [('J7','PH_A'),('J8','PH_B'),('J9','PH_C')]: add(r,n,'WIREPAD','',{1:n},'14AWG wire pad')
add('TP1','UART_TX','TestPoint:TestPoint_Pad_1.0x1.0mm','',{1:'UART_TX'}); add('TP2','UART_RX','TestPoint:TestPoint_Pad_1.0x1.0mm','',{1:'UART_RX'})
for r,n in [('TP3','VBUS'),('TP4','+12V'),('TP5','+3V3'),('TP6','GND'),('TP7','ISENSE_A'),('TP8','ISENSE_B')]: add(r,n,'TestPoint:TestPoint_Pad_D1.5mm','',{1:n},'test pad, bottom side')
for r in ['H1','H2','H3']: add(r,'M2','MountingHole:MountingHole_2.2mm_M2','',{})
POWER_NETS=['VIN',VB,G,'PH_A','PH_B','PH_C','SH_A','SH_B']

# --- v15b brake chopper (all DNP: user hand-solders later). Q9/D4 on F, driver cluster on B.
BS='BRK_SW'
add('J10','BR+','WIREPAD23','',{1:VB},'brake resistor + (VBUS), 12/14AWG wire pad')
add('J11','BR-','WIREPAD23','',{1:BS},'brake resistor - (chopper drain), 12/14AWG wire pad')
add('Q9','JMSL1006AG-13','Package_TO_SOT_SMD:TDSON-8-1','C2890417',{1:G,2:G,3:G,4:'BRK_G',5:BS},'brake chopper low-side FET 100V (DNP)',dnp=True)
add('D4','SS310','Diode_SMD:D_SMA','C15874',{1:VB,2:BS},'brake resistor freewheel Schottky 100V 3A (DNP)',dnp=True)
add('U9','UCC27517DBVR','Package_TO_SOT_SMD:SOT-23-5','C99395',{1:V12,2:G,3:'BRK_IN',4:G,5:'BRK_DRV'},'brake gate driver, 12V supply, 3.3V-logic input (DNP)',dnp=True)
add('R23','10R',R0603,'C22859',{1:'BRK_DRV',2:'BRK_G'},'brake gate resistor (DNP)',dnp=True)
add('R24','10k',R0603,'C25804',{1:'BRK_G',2:G},'brake gate pulldown (DNP)',dnp=True)
add('R25','10k',R0603,'C25804',{1:'BRK_IN',2:G},'brake input pulldown (DNP)',dnp=True)
add('C25','1uF 50V',C0603,'C90540',{1:V12,2:G},'U9 VDD decoupling (DNP)',dnp=True)
