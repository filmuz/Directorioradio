import { useRef } from 'react';
import Animated, {
  useSharedValue,
  useAnimatedStyle,
  withSpring,
  withTiming,
} from 'react-native-reanimated';

export const useAnimation = (initialValue = 0) => {
  const animationValue = useSharedValue(initialValue);

  const animateWithSpring = (targetValue: number) => {
    animationValue.value = withSpring(targetValue);
  };

  const animateWithTiming = (targetValue: number, duration = 300) => {
    animationValue.value = withTiming(targetValue, { duration });
  };

  return {
    animationValue,
    animateWithSpring,
    animateWithTiming,
  };
};
