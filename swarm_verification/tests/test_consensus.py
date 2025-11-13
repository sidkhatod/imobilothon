from src.consensus import weighted_consensus




def test_consensus_positive():
votes = [
{'vote': 'confirm', 'evidence': {'dist_m': 5, 'local_conf': 0.8, 'sensor': 'lidar'}},
{'vote': 'confirm', 'evidence': {'dist_m': 10, 'local_conf': 0.7, 'sensor': 'camera'}},
]
res = weighted_consensus(votes)
assert res['verdict'] == 'validated'




def test_consensus_tentative():
votes = [
{'vote': 'confirm', 'evidence': {'dist_m': 40, 'local_conf': 0.5, 'sensor': 'camera'}},
{'vote': 'unsure', 'evidence': {'dist_m': 100, 'local_conf': 0.3, 'sensor': 'none'}},
]
res = weighted_consensus(votes)
assert res['verdict'] == 'tentative'