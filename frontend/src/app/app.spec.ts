import { TestBed } from '@angular/core/testing';
import { provideHttpClient } from '@angular/common/http';
import { HttpTestingController, provideHttpClientTesting } from '@angular/common/http/testing';

import { App } from './app';

describe('App', () => {
  let http: HttpTestingController;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [App],
      providers: [provideHttpClient(), provideHttpClientTesting()],
    }).compileComponents();
    http = TestBed.inject(HttpTestingController);
  });

  afterEach(() => http.verify()); // no unexpected requests

  function setup() {
    const fixture = TestBed.createComponent(App);
    const app = fixture.componentInstance as any;
    return { fixture, app };
  }

  it('starts with an invalid (empty) form', () => {
    const { app } = setup();
    expect(app.form.valid).toBe(false);
  });

  it('is valid after filling the example', () => {
    const { app } = setup();
    app.fillExample();
    expect(app.form.valid).toBe(true);
  });

  it('rejects bedrooms greater than rooms', () => {
    const { app } = setup();
    app.fillExample();
    app.form.patchValue({ total_bedrooms: 3000 }); // rooms = 2500
    expect(app.form.hasError('bedroomsTooMany')).toBe(true);
  });

  it('does not call the API when the form is invalid', () => {
    const { app } = setup();
    app.submit();
    http.expectNone('/api/predict');
  });

  it('sends income in $10k units and shows the predicted price', async () => {
    const { fixture, app } = setup();
    app.fillExample();
    app.submit();

    const req = http.expectOne('/api/predict');
    expect(req.request.method).toBe('POST');
    expect(req.request.body.median_income).toBe(6); // $60,000 → 6.0
    req.flush({ predicted_price: 324563.85, typical_error: 59758, warning: null });

    await fixture.whenStable();
    const text = (fixture.nativeElement as HTMLElement).textContent ?? '';
    expect(text).toContain('$324,564');
  });

  it('shows a friendly message when the backend is down', async () => {
    const { fixture, app } = setup();
    app.fillExample();
    app.submit();
    http.expectOne('/api/predict').flush(null, { status: 0, statusText: 'Unknown Error' });

    await fixture.whenStable();
    expect((fixture.nativeElement as HTMLElement).textContent).toContain('Is the backend running?');
  });
});
