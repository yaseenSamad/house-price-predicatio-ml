import { CurrencyPipe } from '@angular/common';
import { HttpErrorResponse } from '@angular/common/http';
import { Component, inject, signal } from '@angular/core';
import { AbstractControl, FormBuilder, ReactiveFormsModule, ValidationErrors, Validators } from '@angular/forms';

import { NeighbourhoodInput, OCEAN_PROXIMITY_VALUES, PredictionOutput } from './prediction.models';
import { PredictionService } from './prediction.service';

/** Same consistency rules as the backend's model_validator. */
function consistentCounts(group: AbstractControl): ValidationErrors | null {
  const { total_rooms, total_bedrooms, population, households } = group.value;
  const errors: ValidationErrors = {};
  if (total_bedrooms != null && total_rooms != null && total_bedrooms > total_rooms) errors['bedroomsTooMany'] = true;
  if (households != null && population != null && households > population) errors['householdsTooMany'] = true;
  return Object.keys(errors).length ? errors : null;
}

@Component({
  selector: 'app-root',
  imports: [ReactiveFormsModule, CurrencyPipe],
  templateUrl: './app.html',
  styleUrl: './app.css',
})
export class App {
  private readonly fb = inject(FormBuilder);
  private readonly predictionService = inject(PredictionService);

  protected readonly oceanValues = OCEAN_PROXIMITY_VALUES;
  protected readonly result = signal<PredictionOutput | null>(null);
  protected readonly error = signal<string | null>(null);
  protected readonly loading = signal(false);

  // Ranges mirror backend/app/schemas.py (which mirror the training data from Phase 2).
  protected readonly form = this.fb.group(
    {
      longitude: [null as number | null, [Validators.required, Validators.min(-125), Validators.max(-114)]],
      latitude: [null as number | null, [Validators.required, Validators.min(32), Validators.max(42.5)]],
      housing_median_age: [null as number | null, [Validators.required, Validators.min(1), Validators.max(60)]],
      total_rooms: [null as number | null, [Validators.required, Validators.min(1), Validators.max(40000)]],
      total_bedrooms: [null as number | null, [Validators.min(1), Validators.max(7000)]], // optional
      population: [null as number | null, [Validators.required, Validators.min(1), Validators.max(36000)]],
      households: [null as number | null, [Validators.required, Validators.min(1), Validators.max(6500)]],
      income_dollars: [null as number | null, [Validators.required, Validators.min(5000), Validators.max(150000)]],
      ocean_proximity: ['<1H OCEAN', Validators.required],
    },
    { validators: consistentCounts },
  );

  fillExample(): void {
    this.form.setValue({
      longitude: -118.3, latitude: 34.1, housing_median_age: 30,
      total_rooms: 2500, total_bedrooms: 500, population: 1200, households: 450,
      income_dollars: 60000, ocean_proximity: '<1H OCEAN',
    });
  }

  submit(): void {
    if (this.form.invalid) {
      this.form.markAllAsTouched();
      this.result.set(null); // don't leave an old price next to invalid inputs
      return;
    }
    const v = this.form.getRawValue();
    const input: NeighbourhoodInput = {
      longitude: v.longitude!,
      latitude: v.latitude!,
      housing_median_age: v.housing_median_age!,
      total_rooms: v.total_rooms!,
      total_bedrooms: v.total_bedrooms ?? null,
      population: v.population!,
      households: v.households!,
      median_income: v.income_dollars! / 10_000, // the model was trained on income in $10k units
      ocean_proximity: v.ocean_proximity as NeighbourhoodInput['ocean_proximity'],
    };

    this.loading.set(true);
    this.error.set(null);
    this.predictionService.predict(input).subscribe({
      next: (output) => {
        this.result.set(output);
        this.loading.set(false);
      },
      error: (err: HttpErrorResponse) => {
        this.result.set(null);
        this.loading.set(false);
        this.error.set(
          err.status === 422
            ? 'The server rejected some values: ' + (err.error?.detail?.map((d: { msg: string }) => d.msg).join('; ') ?? '')
            : 'Could not reach the prediction service. Is the backend running?',
        );
      },
    });
  }

  protected invalid(name: string): boolean {
    const control = this.form.get(name);
    return !!control && control.invalid && control.touched;
  }
}
