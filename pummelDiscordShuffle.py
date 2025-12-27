import discord
from discord.ext import commands
import random

intents = discord.Intents.default()
intents.voice_states = True
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.command(name="shuffle_teams")
async def shuffle_teams(ctx):
    # Проверим, в войс-чате ли пользователь
    if ctx.author.voice is None or ctx.author.voice.channel is None:
        await ctx.send("Вы должны быть в голосовом канале, чтобы использовать эту команду.")
        return

    voice_channel = ctx.author.voice.channel
    members = [member for member in voice_channel.members if not member.bot]

    if len(members) < 2:
        await ctx.send("Недостаточно людей в голосовом чате для создания команд.")
        return

    random.shuffle(members)
    teams = [members[i:i+2] for i in range(0, len(members), 2)]

    # Будем слать каждую команду отдельным сообщением, в стиле "Команда 1: @участник1 @участник2"
    for idx, team in enumerate(teams, start=1):
        tags = " ".join(member.mention for member in team)
        await ctx.send(f"Команда {idx}: {tags}")

@bot.event
async def on_ready():
    print(f'Бот {bot.user} запущен и готов!')

# Замените 'YOUR_BOT_TOKEN' на ваш настоящий токен бота:
bot.run('YOUR_BOT_TOKEN')
