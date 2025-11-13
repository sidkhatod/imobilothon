from typing import List
for p in self.peers:
# simulate network latency
threading.Timer(0.05, p.on_receive_report, args=(report,)).start()


def on_receive_report(self, report: HazardReport):
# rudimentary local validation: compute dist and vote if within threshold
# here we compute a fake distance as Euclidean on lat-lon approximate
def latlon_to_m(lat1, lon1, lat2, lon2):
# approximate (not accurate near poles) — fine for sim
return ((lat1 - lat2) ** 2 + (lon1 - lon2) ** 2) ** 0.5 * 111000


dist = latlon_to_m(self.lat, self.lon, report.lat, report.lon)
local_conf = min(1.0, max(0.0, report.conf - (dist / 200.0)))
if dist <= 40:
vote_choice = 'confirm' if local_conf > 0.4 else 'unsure'
else:
vote_choice = 'unsure'


v = Vote(
v=1,
msg_type='vote',
report_id=report.report_id,
an_id=self.node_id[:6],
ts=report.ts,
vote=vote_choice,
evidence={'dist_m': round(dist, 2), 'local_conf': round(local_conf, 2), 'sensor': 'camera'},
sig='',
)
v.sig = sign_canonical_payload(self.keypair, v.to_canonical())
# send back to reporter
threading.Timer(0.02, self._send_vote_to_reporter, args=(report.report_id, v, report.an_id)).start()


def _send_vote_to_reporter(self, report_id: str, vote: Vote, reporter_an_id: str):
# find peer matching reporter_an_id
for p in self.peers:
if p.node_id[:6] == reporter_an_id:
p.on_receive_vote(report_id, vote, self)
return


def on_receive_vote(self, report_id: str, vote: Vote, voter_node: 'SimNode'):
# store vote
if report_id not in self.received_reports:
return
r = self.received_reports[report_id]
if not hasattr(r, 'votes'):
r.votes = []
r.votes.append({'vote': vote.vote, 'evidence': vote.evidence, 'from': voter_node.node_id})


def evaluate_report(self, report_id: str):
r = self.received_reports.get(report_id)
if not r:
return None
votes = getattr(r, 'votes', [])
return weighted_consensus(votes)