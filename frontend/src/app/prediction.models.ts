/** Mirrors backend/app/schemas.py — the request and response of POST /predict. */

export const OCEAN_PROXIMITY_VALUES = ['<1H OCEAN', 'INLAND', 'ISLAND', 'NEAR BAY', 'NEAR OCEAN'] as const;
export type OceanProximity = (typeof OCEAN_PROXIMITY_VALUES)[number];

export interface NeighbourhoodInput {
  longitude: number;
  latitude: number;
  housing_median_age: number;
  total_rooms: number;
  total_bedrooms: number | null;
  population: number;
  households: number;
  median_income: number; // in $10,000 units, as the model was trained
  ocean_proximity: OceanProximity;
}

export interface PredictionOutput {
  predicted_price: number;
  typical_error: number;
  warning: string | null;
}
