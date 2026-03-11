import discord
import requests
import random

TOKEN = "" #add your discord token
PREFIX = "."

CTI_FACTS = [
    "IOCs rot faster than milk. That 'malicious' IP today? Probably hosting cat videos tomorrow. Stop worshipping raw indicators like a cult—context or GTFO.",
    "APT crews got monk-level patience. They'll squat in your network for half a year just chilling before they move. You notice? Congrats, you're already pwned. Wake up earlier next time.",
    "OSINT is criminally slept on. Shodan, VT, Censys, Pastebin—half your intel is literally free if you stop being lazy and actually search. Fancy TIPs won't save dumbasses.",
    "ATT&CK is a fucking map of how bad guys think—not your compliance checkbox bingo card. Stop treating it like a kindergarten sticker sheet or stay clueless forever.",
    "Malware-as-a-Service is cheaper than your Netflix sub. Rent a full ransomware kit on the darknet for pocket change. Script kiddies are eating good—meanwhile you're still patching Windows 7.",
    "Kill Chain's cute for basic attacks, but it falls flat on its face against insiders or supply-chain fuckery. Don't worship 2010 models in 2026—adapt or get rekt.",
    "Zero-days are unicorn shit. 99% of breaches? Unpatched crap, phishing links you clicked, passwords like 'Password123'. Stop chasing Hollywood exploits and patch your damn shit.",
    "Dark web monitoring ain't a crystal ball. Most 'stolen creds' dumps are recycled garbage, ancient breaches, or straight-up scams. Pay for it if you want, but don't cry when it's worthless.",
    "IOCs die quick; TTPs are forever. Flip IPs and domains like socks, but the same shitty techniques stick around. Hunt behavior, not yesterday's hashes, or keep losing.",
    "Threat intel that sits in a PDF no one reads is just expensive noise. If your team can't/won't act on it, you might as well delete it. Fancy reports don't stop breaches—actions do.",
    "Attribution is a clown show. False flags everywhere, nation-states copy each other's homework on purpose. Stop shouting 'Russia!' every time you see Cyrillic in a log—most of the time you're wrong.",
    "Execs want trends and 'how screwed are we?'—not your 500 IOC dump. Analysts want hashes and TTPs. Mix the two and watch the C-suite glaze over while your SOC drowns in noise.",
]

CTI_TIPS = [
    "Yo genius, before you blindly trust that IOC feed, scroll to the bottom and check the last update date. Stale shit = alert fatigue and you looking dumb with false positives. Don't be that guy.",
    "Mapping a campaign to MITRE ATT&CK before you write your fancy report isn't optional, it's basic. Do it or keep embarrassing yourself trying to explain your 'vibes-based' analysis.",
    "Collecting intel like a hoarder won't save you. Prioritize, dipshit. Not every ransomware gang gives a fuck about your mom's bakery or your tiny SaaS app. Focus on what actually can hit you.",
    "Still enriching IOCs by hand like it's 2015? You're doing it wrong, bro. Automate the monkey work or keep wasting your life on copy-paste bullshit while the real analysts sleep.",
    "Slap a confidence level on your intel (high/medium/low) and actually say WHY, coward. Vague 'maybe' shit gets people phished and you get blamed. Grow a spine.",
    "Stop chasing single shiny incidents like a distracted toddler. Track the actors over months/years. Patterns > one-off 'ooh look a new hash' dopamine hits. Think bigger, noob.",
]

GREETINGS = [
    "Hey loser, what's good? Intel again?",
    "Sup. IntelBot online. Try '.help' if your brain is buffering.",
    "What do you want, huh? Memes to laugh at or threat intel to cry over? Pick your poison, clown.",
    "Oh, it's you. Barely saw your lame ass slide in. .help — try not to embarrass yourself.",
]

GLOSSARY = {
    "IOC": "Indicator of Compromise - sketchy IPs, hashes, domains screaming 'we got hacked, dummy'",
    "TTP": "Tactics, Techniques & Procedures - how these sneaky fucks actually pull off their bullshit",
    "APT": "Advanced Persistent Threat - state-sponsored creeps who camp in your network for years like bad roommates",
    "OSINT": "Open Source Intelligence - stuff normies post online that we use to track idiots",
    "C2": "Command & Control - the attacker's puppet strings for their malware slaves",
    "Zero-Day": "Vulnerability so fresh the vendor hasn't even wiped their ass with a patch yet",
    "Kill Chain": "Lockheed's 7-step recipe for how attacks go from 'lol' to 'oh shit we're owned'",
    "ATT&CK": "MITRE's big boy bible of real-world attacker moves (TTPs on steroids)",
    "TIP": "Threat Intelligence Platform - fancy tools like MISP/OpenCTI to hoard all this dirt",
    "ISAC": "Information Sharing and Analysis Center - where your industry nerds swap war stories so you don't get pwned alone",
}

def get_meme():
    try:
        r = requests.get("https://meme-api.com/gimme", timeout=5)
        r.raise_for_status()
        data = r.json()
        return data.get("url"), data.get("title", "meme")
    except Exception:
        return None, None

def build_help_embed():
    embed = discord.Embed(title="IntelBot — commands", color=0x2F3136)
    embed.add_field(
        name="memes and fun",
        value="`.meme` — random meme\n`.hello` — say hi",
        inline=False,)
    embed.add_field(
        name="threat intel",
        value="`.cti` — random CTI fact\n`.tip` — analyst tip\n`.glossary` — key terms",
        inline=False,)
    embed.add_field(name="help", value="`.help` — this message", inline=False)
    embed.set_footer(text="IntelBot")
    return embed

def build_glossary_embed():
    embed = discord.Embed(title="CTI glossary", color=0x5865F2)
    for term, definition in GLOSSARY.items():
        embed.add_field(name=term, value=definition, inline=False)
    embed.set_footer(text="IntelBot")
    return embed

class MyClient(discord.Client):
    async def on_ready(self):
        await self.change_presence(
            activity=discord.Activity(
                type=discord.ActivityType.watching,
                name="the threat landscape"))
        print('Logged on as {0}!'.format(self.user))
    async def on_message(self, message):
        if message.author == self.user:
            return
        content = message.content.strip().lower()
        if content.startswith(f"{PREFIX}help"):
            await message.channel.send(embed=build_help_embed())
        elif content.startswith(f"{PREFIX}meme"):
            url, title = get_meme()
            if url:
                embed = discord.Embed(title=title, color=0xFF6B6B)
                embed.set_image(url=url)
                await message.channel.send(embed=embed)
            else:
                await message.channel.send("couldn't grab a meme right now, try again later")
        elif content.startswith(f"{PREFIX}hello"):
            await message.channel.send(random.choice(GREETINGS))
        elif content.startswith(f"{PREFIX}cti"):
            fact = random.choice(CTI_FACTS)
            embed = discord.Embed(description=fact, color=0x57F287)
            embed.set_footer(text="CTI fact")
            await message.channel.send(embed=embed)
        elif content.startswith(f"{PREFIX}tip"):
            tip = random.choice(CTI_TIPS)
            embed = discord.Embed(description=tip, color=0xFEE75C)
            embed.set_footer(text="analyst tip")
            await message.channel.send(embed=embed)
        elif content.startswith(f"{PREFIX}glossary"):
            await message.channel.send(embed=build_glossary_embed())

intents = discord.Intents.default()
intents.message_content = True

client = MyClient(intents=intents)
client.run(TOKEN)