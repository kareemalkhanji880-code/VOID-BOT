import discord
from discord.ext import commands
from flask import Flask
from threading import Thread

app = Flask('')

@app.route('/')
def home():
    return "Void Bot is Alive!"

def run():
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = Thread(target=run)
    t.start()

intents = discord.Intents.default()
intents.message_content = True
intents.members = True 

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'✅ البوت متصل وجاهز لإضافة أوامر بروبوت!')

@bot.command()
async def hello(ctx):
    await ctx.send(f'أهلاً بك يا {ctx.author.mention}! البوت شغال وجاهز للتطوير 🚀')

keep_alive()
bot.run('MTE5MzE4MzQ5NDQ1Njg3OTE2NA.G6eSPl.375ed6f7eb4843d81da8cdf20c5eb27b92d2ce230aa3fe6f92e31d69d8fb7c34')
