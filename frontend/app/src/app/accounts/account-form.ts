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
import { MAT_DIALOG_DATA, MatDialogModule, MatDialogRef } from '@angular/material/dialog';
import { MatFormFieldModule } from '@angular/material/form-field';
import { MatIconModule } from '@angular/material/icon';
import { MatInputModule } from '@angular/material/input';
import { HttpErrorResponse } from '@angular/common/http';
import { catchError, map, Observable, of } from 'rxjs';
import { AccountsApi } from './accounts-api';
import { Account } from './account';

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

  private readonly account = inject<Account | null>(MAT_DIALOG_DATA);

  readonly title = this.account ? 'Modifier un compte' : 'Ajouter un compte';
  readonly submitLabel = this.account ? 'Enregistrer' : 'Ajouter';

  constructor() {
    if (this.account) {
      this.form.patchValue({
        name: this.account.name,
        number: this.account.number ?? '',
        note: this.account.note ?? '',
      });
    }
  }

  private readonly dialogRef = inject(MatDialogRef<AccountForm>);

  onSubmit() {
    if (this.form.invalid) {
      this.form.markAllAsTouched();
      return;
    }

    let request: Observable<unknown>;
    if (this.account) {
      const patch = this.changedFields(this.account);
      if (!Object.keys(patch).length) {
        this.dialogRef.close(false);
        return;
      }
      request = this.accountsApi.update(this.account.id, patch);
    } else {
      request = this.accountsApi.create(this.form.getRawValue());
    }

    request.subscribe({
      next: () => this.dialogRef.close(true),
      error: (err: HttpErrorResponse) => console.log(err),
    });
  }

  private changedFields(account: Account): Partial<Pick<Account, 'name' | 'number' | 'note'>> {
    const { name, number, note } = this.form.getRawValue();
    const patch: Partial<Pick<Account, 'name' | 'number' | 'note'>> = {};
    if (name !== account.name) patch.name = name;
    if (number !== (account.number ?? '')) patch.number = number;
    if (note !== (account.note ?? '')) patch.note = note;
    return patch;
  }
}
