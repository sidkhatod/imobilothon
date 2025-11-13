from src.protocol import HazardReport, now_iso, make_report_id




def test_report_roundtrip():
ts = now_iso()
rid = make_report_id('d1', ts, 12.0, 77.0, 'pothole')
r = HazardReport(1, 'report', rid, 'an1', ts, 12.0, 77.0, 0.0, 30.0, 'pothole', [0,0,1,1], 0.9, 'cam', '', 30)
j = r.to_json()
r2 = HazardReport.from_json(j)
assert r2.report_id == r.report_id