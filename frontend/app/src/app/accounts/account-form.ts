import { Component, inject } from '@angular/core';
import {
  AsyncValidatorFn,
  FormControl,
  FormGroup,
  FormsModule,
  ReactiveFormsModule,
  Validators,
} from '@angular/forms';
import { MatButtonModule } from '@angular/material/button';
import { MatDialogModule, MatDialogRef } from '@angular/material/dialog';
import { MatFormFieldModule } from '@angular/material/form-field';
import { MatIconModule } from '@angular/material/icon';
import { MatInputModule } from '@angular/material/input';
import { HttpErrorResponse } from '@angular/common/http';
import { catchError, map, of } from 'rxjs';
import { AccountsApi } from './accounts-api';

@Component({
  selector: 'app-account-form',
  imports: [
    FormsModule,
    ReactiveFormsModule,
    MatFormFieldModule,
    MatInputModule,
    MatButtonModule,
    MatIconModule,
    MatDialogModule,
    MatButtonModule,
  ],
  templateUrl: './account-form.html',
  styleUrl: './account-form.css',
})
export class AccountForm {
  readonly title = 'Ajouter un compte';
  readonly submitLabel = 'Ajouter';

  private readonly accountsApi = inject(AccountsApi);

  private readonly nameUnique: AsyncValidatorFn = (control) => {
    const name = control.value?.trim();
    if (!name) return of(null);
    return this.accountsApi.searchByName(name).pipe(
      map(() => ({ nameTaken: true })),
      catchError((err: HttpErrorResponse) => (err.status === 404 ? of(null) : of(null))),
    );
  };

  readonly name = new FormControl('', {
    nonNullable: true,
    validators: [Validators.required, Validators.minLength(2), Validators.maxLength(64)],
    asyncValidators: [this.nameUnique],
    updateOn: 'blur',
  });
  readonly number = new FormControl('', {
    nonNullable: true,
    validators: [Validators.maxLength(256)],
  });
  readonly note = new FormControl('', {
    nonNullable: true,
    validators: [Validators.maxLength(256)],
  });
  readonly form = new FormGroup({ name: this.name, number: this.number, note: this.note });

  private readonly dialogRef = inject(MatDialogRef<AccountForm>);

  onSubmit() {
    if (this.form.invalid || this.form.pending) {
      this.form.markAllAsTouched();
      return;
    }
    const account = this.form.getRawValue();
    this.accountsApi.create(account).subscribe({
      next: () => this.dialogRef.close(true),
      error: (err: HttpErrorResponse) => console.log(err),
    });
  }
}
