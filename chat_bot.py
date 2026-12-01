

def bot(msg):
    answer = 'bot: how can I help?'
    return answer


def main():
    user_input = input('ask anything!')
    bot_answer = bot(user_input)
    print(bot_answer)


if __name__ == '__main__':
    main()
