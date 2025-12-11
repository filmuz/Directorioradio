import { Audio } from 'expo-av';

export class AudioService {
  private sound: Audio.Sound | null = null;

  async playSound(uri: string): Promise<void> {
    try {
      // Unload previous sound if exists
      if (this.sound) {
        await this.sound.unloadAsync();
      }

      // Create and load new sound
      const { sound } = await Audio.Sound.createAsync(
        { uri },
        { shouldPlay: true }
      );

      this.sound = sound;
    } catch (error) {
      console.error('Error playing sound:', error);
    }
  }

  async stopSound(): Promise<void> {
    try {
      if (this.sound) {
        await this.sound.stopAsync();
      }
    } catch (error) {
      console.error('Error stopping sound:', error);
    }
  }

  async pauseSound(): Promise<void> {
    try {
      if (this.sound) {
        await this.sound.pauseAsync();
      }
    } catch (error) {
      console.error('Error pausing sound:', error);
    }
  }

  async resumeSound(): Promise<void> {
    try {
      if (this.sound) {
        await this.sound.playAsync();
      }
    } catch (error) {
      console.error('Error resuming sound:', error);
    }
  }

  async unloadSound(): Promise<void> {
    try {
      if (this.sound) {
        await this.sound.unloadAsync();
        this.sound = null;
      }
    } catch (error) {
      console.error('Error unloading sound:', error);
    }
  }
}

export const audioService = new AudioService();
