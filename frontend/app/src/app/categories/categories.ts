import { Component, inject } from '@angular/core';
import { CategoriesApi } from './categories-api';
import { rxResource } from '@angular/core/rxjs-interop';
import { Category } from './category';
import { MatTableModule } from '@angular/material/table';
import { MatDialog } from '@angular/material/dialog';
import { CategoryForm } from './category-form';
import { MatButtonModule } from '@angular/material/button';
import { MatIconModule } from '@angular/material/icon';

@Component({
  selector: 'app-categories',
  imports: [MatButtonModule, MatIconModule, MatTableModule],
  templateUrl: './categories.html',
  styleUrl: './categories.css',
})
export class Categories {
  readonly displayedColumns = ['name', 'note', 'actions'] as const;

  private readonly categoriesApi = inject(CategoriesApi);

  readonly categories = rxResource({
    stream: () => this.categoriesApi.getAll(),
    defaultValue: [] as Category[],
  });

  private readonly dialog = inject(MatDialog);

  onCreateCategory() {
    this.dialog
      .open(CategoryForm)
      .afterClosed()
      .subscribe((created) => {
        if (created) this.categories.reload();
      });
  }

  onEdit(category: Category) {
    this.dialog
      .open(CategoryForm, { data: category })
      .afterClosed()
      .subscribe((updated) => {
        if (updated) this.categories.reload();
      });
  }

  onDelete(category: Category) {
    const id = category.id;
    this.categoriesApi.delete(id).subscribe(() => this.categories.reload());
  }
}
