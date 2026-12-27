8a3280b2e81ef221d242a59039cfc2822f5d6f91 cf9fcc572ee46eb5a21a79769c44e7215c376297
T2.AC1 to T2.AC7 marked met by the reviewer; the confirmed blocker below has ac=scope, so it attaches to every criterion it touches (T2.AC1).

F1.1 sev=blocking trigger=B1 ac=scope at=.dev/eval-workspaces/exp-cost-recording/expcost/recorderrule.py:46 anchor="`(T - R) * 100 > 3 * T` in whole numbers" chk=y,n,n,n family=unchecked-total-counts fix=Require every count of the last running total to be a whole number of 0 or more; otherwise report fail with the file and line. first=A1 origin=new: A total of NaN or Infinity gives pass; 1.02 or true passes; null or a string raises an uncaught TypeError and skips every later session.
