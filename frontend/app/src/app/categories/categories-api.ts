import { HttpClient } from '@angular/common/http';
import { inject, Service } from '@angular/core';
import { Category } from './category';
import { Observable } from 'rxjs';

@Service()
export class CategoriesApi {
  private readonly http = inject(HttpClient);
  private readonly url = '/api/categories';

  getAll(): Observable<Category[]> {
    return this.http.get<Category[]>(this.url);
  }

  create(category: Pick<Category, 'name' | 'note'>): Observable<Category> {
    category.note = category.note || null;

    return this.http.post<Category>(this.url, category);
  }

  update(id: number, category: Partial<Pick<Category, 'name' | 'note'>>): Observable<void> {
    return this.http.patch<void>(`${this.url}/${id}`, category);
  }

  delete(id: string | number): Observable<null> {
    return this.http.delete<null>(`${this.url}/${id}`);
  }

  searchByName(name: string): Observable<Category[]> {
    return this.http.post<Category[]>(this.url + '/search', { name });
  }
}
