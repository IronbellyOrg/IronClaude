# prints tool_use Skill names and the matching tool_result error flag + length (no text)
select(.type=="assistant") | .message.content[]? | select(.type=="tool_use") | "tool_use \(.name) \(.input.skill // "")"
