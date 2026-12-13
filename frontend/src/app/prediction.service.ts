import { HttpClient } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import { Observable } from 'rxjs';

import { NeighbourhoodInput, PredictionOutput } from './prediction.models';

/** Talks to the FastAPI backend. '/api' is proxied to it (proxy.conf.json in dev, nginx in Docker). */
@Injectable({ providedIn: 'root' })
export class PredictionService {
  private readonly http = inject(HttpClient);
  private readonly apiUrl = '/api';

  predict(input: NeighbourhoodInput): Observable<PredictionOutput> {
    return this.http.post<PredictionOutput>(`${this.apiUrl}/predict`, input);
  }
}
