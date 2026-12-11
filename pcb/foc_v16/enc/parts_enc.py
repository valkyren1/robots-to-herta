# X-EX01 v16 ENCODER board: MT6701 SSI -> RS-422 (SP3490 x2), local LDO from ENC_12V. Single source for sch/pcb/BOM.
R0603='Resistor_SMD:R_0603_1608Metric'; C0603='Capacitor_SMD:C_0603_1608Metric'; C0805='Capacitor_SMD:C_0805_2012Metric'
SO8='Package_SO:SOIC-8_3.9x4.9mm_P1.27mm'
P=[]
def add(ref,val,fp,lcsc,pads,desc='',dnp=False): P.append(dict(ref=ref,val=val,fp=fp,lcsc=lcsc,pads=pads,desc=desc,dnp=dnp))
G='GND'; V3='+3V3'
add('U1','MT6701CT-STD-R',SO8,'C3003196',{1:V3,2:V3,3:'OUT_NC',4:G,5:'PUSH_NC',6:'S_DO',7:'S_CLK',8:'S_CSN'},'14-bit magnetic angle sensor, SSI mode (MODE=VDD); package centre = magnet axis')
add('U2','SP3490EN-L/TR',SO8,'C26735',{1:V3,2:'S_CLK',3:'S_DO',4:G,5:'DO_P',6:'DO_N',7:'CLK_N',8:'CLK_P'},'RS-422: receives CLK, drives DO')
add('U3','SP3490EN-L/TR',SO8,'C26735',{1:V3,2:'S_CSN',3:G,4:G,7:'CS_N',8:'CS_P'},'RS-422: receives CSN (driver unused, DI=GND)')
add('R1','120R',R0603,'C22787',{1:'CLK_P',2:'CLK_N'},'CLK termination (receiver end)')
add('R2','120R',R0603,'C22787',{1:'CS_P',2:'CS_N'},'CS termination (receiver end)')
add('D1','PSM712','Package_TO_SOT_SMD:SOT-23','C32677',{1:'CLK_P',2:'CLK_N',3:G},'TVS RS-422')
add('D2','PSM712','Package_TO_SOT_SMD:SOT-23','C32677',{1:'CS_P',2:'CS_N',3:G},'TVS RS-422')
add('D3','PSM712','Package_TO_SOT_SMD:SOT-23','C32677',{1:'DO_P',2:'DO_N',3:G},'TVS RS-422')
add('R3','47R',  'Resistor_SMD:R_0805_2012Metric','C17714',{1:'ENC_12V',2:'VIN_F'},'series R: RC filter + shares LDO dissipation')
add('C1','1uF 50V',C0603,'C90540',{1:'ENC_12V',2:G})
add('C2','1uF 50V',C0603,'C90540',{1:'VIN_F',2:G})
add('U4','HT7533-1','Package_TO_SOT_SMD:SOT-89-3','C14289',{1:G,2:'VIN_F',3:V3},'3.3V LDO, 30V in')
add('C3','10uF',C0805,'C15850',{1:V3,2:G})
add('C4','100nF',C0603,'C14663',{1:V3,2:G},'U1 decoupling')
add('C5','100nF',C0603,'C14663',{1:V3,2:G},'U2 decoupling')
add('C6','100nF',C0603,'C14663',{1:V3,2:G},'U3 decoupling')
add('J1','ENC GH1.25-8P','Connector_JST:JST_GH_SM08B-GHS-TB_1x08-1MP_P1.25mm_Horizontal','C2829257',
    {1:'ENC_12V',2:G,3:'CLK_P',4:'CLK_N',5:'CS_P',6:'CS_N',7:'DO_P',8:'DO_N'},'same pinout as main J12; 1:1 GH cable')
for i in range(3): add(f'H{i+1}','M2','MountingHole:MountingHole_2.2mm_M2','',{})
