/**
 * Configuration for the live external testing space.
 * Set VITE_LIVE_SPACE_URL in .env to override dynamically.
 */
export const LIVE_SPACE_CONFIG = {
  url: (import.meta as any).env?.VITE_LIVE_SPACE_URL || 'https://kafal-ai-platform.yellowplant-4005cc80.southeastasia.azurecontainerapps.io',
  label: 'Test Model Live (Visit Space)',
  tag: 'Live v4 Model Space',
  description: 'Try the fine-tuned mT5-small v4 production checkpoint live on Microsoft Azure.',
};
