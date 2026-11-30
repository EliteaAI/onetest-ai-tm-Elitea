---
name: QA3513CodeNames
description: 'Test data for #3513: LLM node, then two code nodes. Used to check that Run details label code-node steps with the node name.'
model: global.anthropic.claude-sonnet-5-5
max_tokens: -1
agent_type: pipeline
step_limit: 25
state:
  input:
    type: str
  messages:
    type: list
  transform_out:
    type: str
  summary_out:
    type: str
entry_point: Prepare
nodes:
- id: Prepare
  type: llm
  prompt:
    type: string
    value: ''
  input:
  - input
  output:
  - messages
  structured_output: false
  transition: Transform_Data
  input_mapping:
    system:
      type: fixed
      value: 'You are a test fixture. Reply with exactly one line: PREPARED'
    task:
      type: fstring
      value: '{input}'
    chat_history:
      type: fixed
      value: []
- id: Transform_Data
  type: code
  code:
    type: fixed
    value: |-
      transform_out = "TRANSFORMED-3513"
      print(transform_out)
  input: []
  output:
  - transform_out
  structured_output: false
  transition: Summarize_Result
- id: Summarize_Result
  type: code
  code:
    type: fixed
    value: |-
      summary_out = "SUMMARY-3513"
      print(summary_out)
  input: []
  output:
  - summary_out
  structured_output: false
  transition: END
---
