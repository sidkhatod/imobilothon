from dataclasses import dataclass, asdict
"report_id": self.report_id,
"an_id": self.an_id,
"ts": self.ts,
"lat": round(self.lat, 6),
"lon": round(self.lon, 6),
"heading": round(self.heading, 2),
"speed_kmh": round(self.speed_kmh, 2),
"hazard_type": self.hazard_type,
"bbox": self.bbox,
"conf": round(self.conf, 3),
"source": self.source,
"ttl_seconds": self.ttl_seconds,
}
return json.dumps(payload, separators=(",",":"), sort_keys=True)


def to_json(self) -> str:
return json.dumps(asdict(self), separators=(",",":"))


@staticmethod
def from_json(s: str):
d = json.loads(s)
return HazardReport(**d)




@dataclass
class Vote:
v: int
msg_type: str
report_id: str
an_id: str
ts: str
vote: str # confirm | reject | unsure
evidence: dict
sig: str = ""


def to_canonical(self) -> str:
payload = {
"v": self.v,
"msg_type": self.msg_type,
"report_id": self.report_id,
"an_id": self.an_id,
"ts": self.ts,
"vote": self.vote,
"evidence": self.evidence,
}
return json.dumps(payload, separators=(",",":"), sort_keys=True)


def to_json(self) -> str:
return json.dumps(asdict(self), separators=(",",":"))


@staticmethod
def from_json(s: str):
d = json.loads(s)
return Vote(**d)