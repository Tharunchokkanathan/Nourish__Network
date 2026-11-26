import asyncio
import edge_tts

VOICE = 'en-US-ChristopherNeural'
SCRIPT = '''Nourish Network connects surplus food directly to those in need.
Users authenticate with statutory FSSAI and DARPAN credentials.
In the Seller Portal, kitchens track active surplus batches.
Chefs list meals in seconds with portion counts and expiry timers.
In the Buyer Portal, verified NGOs browse surplus meals.
Shelters claim portions into cart and confirm instant delivery.
Orders generate an encrypted Pickup Pass with four-digit PIN and QR.
Kitchens verify the PIN on-site for zero-dispute physical delivery.
The Admin Command Center tracks handovers and Section 135 CSR credits.
Nourish Network: Turning surplus into sustenance.'''

async def main():
    comm = edge_tts.Communicate(SCRIPT, VOICE, rate='+23%')
    sentences = []
    async for chunk in comm.stream():
        if chunk['type'] == 'SentenceBoundary':
            t = chunk['offset'] / 10_000_000
            dur = chunk['duration'] / 10_000_000
            txt = chunk['text']
            sentences.append((t, t + dur, txt))
            
    print(f"Total sentences: {len(sentences)}")
    for i, (st, et, txt) in enumerate(sentences):
        print(f"Sentence {i}: ({st:5.2f}s - {et:5.2f}s) -> {txt}")

asyncio.run(main())
