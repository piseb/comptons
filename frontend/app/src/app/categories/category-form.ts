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
import { map, Observable, of } from 'rxjs';
import { CategoriesApi } from './categories-api';
import { Category } from './category';

@Component({
  selector: 'app-category-form',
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
  templateUrl: './category-form.html',
  styleUrl: './category-form.css',
})
export class CategoryForm {
  private readonly categoriesApi = inject(CategoriesApi);

  private readonly category = inject<Category | null>(MAT_DIALOG_DATA);

  readonly title = this.category ? 'Modifier une catégorie' : 'Ajouter une catégorie';
  readonly submitLabel = this.category ? 'Enregistrer' : 'Ajouter';

  private readonly nameUnique: AsyncValidatorFn = (control) => {
    const name = control.value?.trim();
    if (!name || name === this.category?.name) return of(null);
    return this.categoriesApi
      .searchByName(name)
      .pipe(map((r) => (r.length === 0 ? null : { nameTaken: true })));
  };

  readonly name = new FormControl('', {
    nonNullable: true,
    validators: [Validators.required, Validators.minLength(2), Validators.maxLength(64)],
    asyncValidators: [this.nameUnique],
    updateOn: 'blur',
  });

  readonly note = new FormControl('', {
    nonNullable: true,
    validators: [Validators.maxLength(256)],
  });

  readonly form = new FormGroup({ name: this.name, note: this.note });

  constructor() {
    if (this.category) {
      this.form.patchValue({
        name: this.category.name,
        note: this.category.note ?? '',
      });
    }
  }

  private readonly dialogRef = inject(MatDialogRef<CategoryForm>);

  onSubmit() {
    if (this.form.invalid) {
      this.form.markAllAsTouched();
      return;
    }

    let request: Observable<unknown>;
    if (this.category) {
      const patch = this.changedFields(this.category);
      if (!Object.keys(patch).length) {
        this.dialogRef.close(false);
        return;
      }
      request = this.categoriesApi.update(this.category.id, patch);
    } else {
      request = this.categoriesApi.create(this.form.getRawValue());
    }

    request.subscribe({
      next: () => this.dialogRef.close(true),
      error: (err: HttpErrorResponse) => console.log(err),
    });
  }

  private changedFields(category: Category): Partial<Pick<Category, 'name' | 'note'>> {
    const { name, note } = this.form.getRawValue();
    const patch: Partial<Pick<Category, 'name' | 'note'>> = {};
    if (name !== category.name) patch.name = name;
    if (note !== (category.note ?? '')) patch.note = note;
    return patch;
  }
}
