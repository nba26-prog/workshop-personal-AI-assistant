from client import create_client, ask_api
from messages import clear_history
from storage import save_history, load_history


def show_help():
    print("Available commands:")
    print("- help: Display available commands")
    print("- history: Show conversation history")
    print("- clear: Clear conversation history")
    print("- exit: Quit the application")


def show_history(messages):
    for message in messages:
        print(message["role"] + ":", message["content"])

def show_response(response):
    answer = response.choices[0].message.content

    if answer:
        print("AI:", answer)
    else:
        print("AI: (the model returned no text)")

    print("Model:", response.model)

    if response.choices[0].finish_reason == "length":
        print("(The answer was cut because it reached the length limit.)")

    if response.usage:
        print("Tokens - input:", response.usage.prompt_tokens,
              "| output:", response.usage.completion_tokens,
              "| total:", response.usage.total_tokens)
    else:
        print("Token usage not available.")

    return answer


def main():
    client = create_client()
    messages = load_history()
    use_limit = True

    print("Personal AI assistant ready. Type 'help' to see the commands.")
    print("Messages loaded from history:", len(messages) - 1)

    while True:
        question = input("You: ").strip()
        commande = question.lower()

        if commande in ("exit", "quit"):
            print("Goodbye!")
            break
        elif commande == "help":
            show_help()
        elif commande == "history":
            show_history(messages)
        elif commande == "clear":
            messages = clear_history(messages)
            save_history(messages)
            print("Conversation history cleared.")
        elif question == "":
            continue
        else:
            messages.append({"role": "user", "content": question})
            response, use_limit = ask_api(client, messages, use_limit)

            if response is None:
                messages.pop()
            else:
                answer = show_response(response)
                if answer:
                    messages.append({"role": "assistant", "content": answer})
                    save_history(messages)
                else:
                    messages.pop()


if __name__ == "__main__":
    main()


    

