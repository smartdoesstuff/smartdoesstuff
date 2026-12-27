from pathlib import Path
from subprocess import CalledProcessError, check_output
from xml.etree import ElementTree


def refresh(name, url, label):
    try:
        image = check_output(["curl", "-fsSL", "--max-time", "15", url])
        root = ElementTree.fromstring(image)
        if root.tag != "{http://www.w3.org/2000/svg}svg" or label not in "".join(root.itertext()):
            raise ValueError("Unexpected card content")
    except (CalledProcessError, ElementTree.ParseError, ValueError) as error:
        print(f"Keeping existing {name} card: {error}")
        return
    Path(f"assets/{name}.svg").write_bytes(image)


refresh(
    "stats",
    "https://github-readme-stats.vercel.app/api?username=smartdoesstuff&theme=github_dark&hide_border=true&show_icons=true&disable_animations=true",
    "Total Stars Earned",
)
refresh(
    "streak",
    "https://github-readme-streak-stats.herokuapp.com/?user=smartdoesstuff&theme=github-dark-blue&hide_border=true",
    "Current Streak",
)
