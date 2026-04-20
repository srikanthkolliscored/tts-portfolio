"""Generate 3 TTS voiceover samples using Kokoro-82M (open-source).

Samples:
  1. Real-estate apartment listing (matches target Upwork job)
  2. Product advertisement
  3. Documentary-style narration
"""

from pathlib import Path

import numpy as np
import soundfile as sf
from kokoro import KPipeline

OUT_DIR = Path(__file__).parent / "audio"
OUT_DIR.mkdir(exist_ok=True)

SAMPLES = [
    {
        "filename": "01_apartment_listing.wav",
        "title": "Real-Estate Apartment Listing",
        "voice": "af_bella",
        "text": (
            "Welcome to this stunning two-bedroom apartment in the heart of downtown. "
            "Step inside and be greeted by an open-concept living area bathed in natural light, "
            "with floor-to-ceiling windows overlooking the city skyline. "
            "The modern kitchen features quartz countertops, stainless steel appliances, "
            "and a spacious island perfect for entertaining. "
            "Both bedrooms offer generous closet space, and the master suite includes a private balcony. "
            "Residents enjoy access to a rooftop pool, fitness center, and twenty-four-hour concierge. "
            "Don't miss this rare opportunity. Schedule your private tour today."
        ),
    },
    {
        "filename": "02_product_ad.wav",
        "title": "Product Advertisement",
        "voice": "am_michael",
        "text": (
            "Introducing the all-new Aurora Pro. "
            "Crafted from aerospace-grade aluminum and engineered for professionals who demand more, "
            "Aurora Pro delivers blazing speed, all-day battery life, and a stunning display "
            "that brings your work to life. "
            "Available now, starting at nine hundred ninety-nine dollars. "
            "Aurora Pro. Built for what's next."
        ),
    },
    {
        "filename": "03_narration.wav",
        "title": "Documentary Narration",
        "voice": "af_heart",
        "text": (
            "In the highlands of Iceland, where black sand meets endless sky, "
            "a single river carves its path through ancient volcanic rock. "
            "For a thousand years, the people of this land have spoken of the silent valley, "
            "a place where the wind forgets its song, and time itself seems to pause. "
            "Today, we journey to the edge of that silence."
        ),
    },
]


def main():
    print("Loading Kokoro-82M pipeline (American English)...")
    pipeline = KPipeline(lang_code="a")

    for sample in SAMPLES:
        print(f"\nGenerating: {sample['title']}  (voice={sample['voice']})")
        chunks = []
        generator = pipeline(sample["text"], voice=sample["voice"], speed=1.0)
        for _i, (_gs, _ps, audio) in enumerate(generator):
            chunks.append(audio)

        combined = np.concatenate(chunks, axis=0)
        out_path = OUT_DIR / sample["filename"]
        sf.write(out_path, combined, 24000)
        dur = len(combined) / 24000
        print(f"  -> {out_path.name}  ({dur:.1f}s, {out_path.stat().st_size // 1024} KB)")

    print("\nDone. 3 samples in audio/")


if __name__ == "__main__":
    main()
