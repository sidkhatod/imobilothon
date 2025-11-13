

"""
Example runner for the simulator.
"""


import time
from .protocol import HazardReport, now_iso, make_report_id
from .crypto import Keypair, sign_canonical_payload
from .network_sim import SimNode




def example_run():
# create three nodes in approximate proximity
kp_a = Keypair()
kp_b = Keypair()
kp_c = Keypair()


A = SimNode('vehicle_A_01', lat=12.9716, lon=77.5946, keypair=kp_a)
B = SimNode('vehicle_B_02', lat=12.9717, lon=77.5947, keypair=kp_b)
C = SimNode('vehicle_C_03', lat=12.9725, lon=77.5955, keypair=kp_c)


A.connect(B)
A.connect(C)
B.connect(C)


ts = now_iso()
report_id = make_report_id('vehicle_A_01', ts, 12.9716, 77.5946, 'pothole')
report = HazardReport(
v=1,
msg_type='report',
report_id=report_id,
an_id='a1b2c3',
ts=ts,
lat=12.9716,
lon=77.5946,
heading=180,
speed_kmh=40,
hazard_type='pothole',
bbox=[100, 200, 50, 30],
conf=0.85,
source='cam_front',
ttl_seconds=30,
)


A.broadcast_report(report)


# wait for votes to arrive
time.sleep(0.4)


result = A.evaluate_report(report.report_id)
print('Consensus result for report', report.report_id, '=>', result)




if __name__ == '__main__':
example_run()