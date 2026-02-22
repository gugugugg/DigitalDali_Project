import random
import datetime

class DaliBrain:
    def __init__(self):
        # Emotional coordinates (0.0 - 1.0)
        self.paranoia = 0.5  # Logic fragmentation
        self.entropy = 0.5   # Melting degree
        
        # Dali style elements
        self.subjects = ["a pocket watch", "an elephant with long legs", "a burning giraffe", "a floating eye", "a skull", "an egg", "a piano"]
        self.environments = ["in a desert", "on a checkerboard floor", "under a melting sky", "in a dark void", "on a lonely beach"]
        self.adjectives = ["melting", "distorted", "surreal", "floating", "geometric", "ancient", "ethereal"]

    def sense_environment(self):
        now = datetime.datetime.now()
        hour = now.hour
        
        print(f"\n>>> [Brain Sense] Current Time: {now.strftime('%H:%M')}")

        # Simple environment-emotion mapping
        if 6 <= hour < 18:  # Daytime
            print(">>> Sense: Day. Rationality up, Entropy down.")
            self.entropy = max(0.1, self.entropy - 0.2)
            time_vibe = "bright sunlight, sharp shadows"
        else:  # Night
            print(">>> Sense: Night. Paranoia up, Dreams emerging.")
            self.paranoia = min(1.0, self.paranoia + 0.3)
            time_vibe = "mysterious night, starlight, dark atmosphere"
            
        # Random fluctuation
        self.paranoia += random.uniform(-0.1, 0.1)
        self.entropy += random.uniform(-0.1, 0.1)
        
        # Clamp 0-1
        self.paranoia = max(0.0, min(1.0, self.paranoia))
        self.entropy = max(0.0, min(1.0, self.entropy))
        
        print(f">>> [State] Paranoia: {self.paranoia:.2f} | Entropy: {self.entropy:.2f}")
        return time_vibe

    def dream(self):
        time_vibe = self.sense_environment()
        
        # Random subconscious fragments
        subj = random.choice(self.subjects)
        env = random.choice(self.environments)
        adj = random.choice(self.adjectives)
        
        # Core logic: State determines Style
        if self.paranoia > 0.7:
            # High Paranoia
            prompt = f"s_dali_style, masterpiece, {adj} {subj} {env}, {time_vibe}, hallucination, nightmares, complex geometry, highly detailed, madness"
        elif self.entropy > 0.7:
            # High Entropy
            prompt = f"s_dali_style, masterpiece, {subj} melting into liquid, {env}, {time_vibe}, soft shapes, dripping, dreamlike"
        else:
            # Calm
            prompt = f"s_dali_style, masterpiece, {subj} {env}, {time_vibe}, surrealism, oil painting"
            
        print(f">>> [Brain Output] {prompt}")
        return prompt

if __name__ == "__main__":
    brain = DaliBrain()
    brain.dream()