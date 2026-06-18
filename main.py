from dotenv import load_dotenv
from langchain.messages import HumanMessage
from langgraph.graph import END, StateGraph

from chains import generation_chain, reflection_chain
from state import MyState

load_dotenv()

## implementing nodes: ##

# defining constants:
GENERATE = 'generate'
REFLECT = 'reflect'

# nodes helper methods:
def generation_node(state: MyState):  # this helper function is responsible for generation of a new tweet, it'll append it
    return { "messages": [generation_chain.invoke({"messages": state["messages"]})]}

def reflection_node(state: MyState):
    res = reflection_chain.invoke({"messages": state["messages"]})  # we want to frame that the review is from human
    return { "messages" : [HumanMessage(content=res.content)]}

def should_continue(state: MyState):
    if len(state["messages"]) > 2:
        return END
    return REFLECT

# graph:
builder = StateGraph(MyState)
builder.add_node(GENERATE, generation_node)
builder.add_node(REFLECT, reflection_node)
builder.set_entry_point(GENERATE)
builder.add_conditional_edges(GENERATE, should_continue, {
    REFLECT: REFLECT, 
    END: END
})
builder.add_edge(REFLECT, GENERATE)

app = builder.compile()

def main():
    print("Hello from twitter-reflection-agent!")
    input = [HumanMessage(content="""Make this tweet better:"
                                    @LangChainAI
            — newly Tool Calling feature is seriously underrated.

            After a long wait, it's  here- making the implementation of agents across different models with function calling - super easy.

            Made a video covering their newest blog post

                                  """)]
    response = app.invoke({"messages": input})

    print("==response==", response)


if __name__ == "__main__":
    main()
