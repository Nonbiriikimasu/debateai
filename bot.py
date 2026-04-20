import discord
from discord import app_commands
from discord.ext import commands
import os
from debate_engine import build_prompt

# 本来は .env から読み込みますが、Web上で直接作る際は一旦器だけ作ります
TOKEN = "YOUR_DISCORD_BOT_TOKEN" 

class MyBot(commands.Bot):
    def __init__(self):
        intents = discord.Intents.default()
        intents.message_content = True
        super().__init__(command_prefix="/", intents=intents)

    async def setup_hook(self):
        # スラッシュコマンドを同期
        await self.tree.sync()

bot = MyBot()

@bot.event
async def on_ready():
    print(f'Logged in as {bot.user} (ID: {bot.user.id})')

# /debate コマンドの実装
@bot.tree.command(name="debate", description="AIデベーターに論を作らせる")
@app_commands.describe(
    motion="ディベートのお題",
    side="立場 (gov: 賛成, opp: 反対)",
    speech_type="スピーチの種類 (constructive, rebuttal, whip)"
)
async def debate(interaction: discord.Interaction, motion: str, side: str, speech_type: str):
    await interaction.response.defer() # 処理に時間がかかるので一旦「考え中」にする
    
    # AI.txt のロジックを移植した関数を呼び出す
    system_p, user_p = build_prompt(motion, side, speech_type)
    
    # ここに Groq API 等の呼び出しを記述します（後述）
    response_text = f"【{side}の{speech_type}】\n（ここにAIの回答が表示されます）\n\nお題: {motion}"
    
    await interaction.followup.send(response_text)

bot.run(TOKEN)
