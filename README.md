# first step:
- first thing is implementation of chains: generator chain and reflector chain; both are created in chains.py file
- creation of chains include writing the prompt using ChatPromptTemplate, and then creating the chain using LCEL 


# second step:
- defining nodes, and then creating and connecting the graph (nodes, edges, conditional edges, compile)
- Node functions must return a partial state update — a dict containing only the keys you want to update.
- as our state is defined like: 
    class MyState(TypedDict):
    messages: Annotated[list, add_messages]  # ← the magic is HERE  # The add_messages is a reducer function. LangGraph uses it to decide how to merge the returned value into the existing state.

- So return {"messages": [...]} means: "update only the messages field of the state".
- The value is a list because you might want to add one or more messages at once in a single node. Even if it's just one message,
  LangGraph expects a list to stay consistent.

- the flow of updating looks like: 
```
    State: { messages: [msg1, msg2] }
            ↓
    generation_node runs → returns { "messages": [msg3] }
            ↓
    LangGraph calls: add_messages([msg1, msg2], [msg3])
            ↓
    State: { messages: [msg1, msg2, msg3] }  ✅
```

-basic reflection agent:
image.png

