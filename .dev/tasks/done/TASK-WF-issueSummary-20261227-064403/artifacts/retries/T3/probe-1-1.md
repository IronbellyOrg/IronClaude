8b6618778ac235bd3cb994fad4acb231cae971ec
family=bullet-placement
search: grep -n -E -e ^- (A reply that carries|\*\*Every typed send|A duplicate ack) src/superclaude/core/WORKER-CONTRACT.md
before:
203:- A reply that carries a relayed Ruling is never copied into a terminal: A1b and A3 type nothing for it, w
204:- A reply that carries a Decide answer, sent with `orca orchestration reply`, is never copied into a termi
205:- **Every typed send is checked.** This covers every send the coordinator types into a worker's terminal, 
206:- A duplicate ack is a no-op. An ack does not prove the answer was right: the outcome is still read from t
after:
203:- A reply that carries a relayed Ruling is never copied into a terminal: A1b and A3 type nothing for it, w
204:- **Every typed send is checked.** This covers every send the coordinator types into a worker's terminal, 
205:- A reply that carries a Decide answer, sent with `orca orchestration reply`, is never copied into a termi
206:- A duplicate ack is a no-op. An ack does not prove the answer was right: the outcome is still read from t
