import { HttpClient } from '@angular/common/http';
import { inject, Service } from '@angular/core';
import { Account } from './account';
import { Observable } from 'rxjs';

@Service()
export class AccountsApi {
  private readonly http = inject(HttpClient);
  private readonly url = '/api/accounts';

  getAll(): Observable<Account[]> {
    return this.http.get<Account[]>(this.url);
  }

  create(account: Pick<Account, 'name' | 'number' | 'note'>): Observable<Account> {
    account.number = account.number || null;
    account.note = account.note || null;

    return this.http.post<Account>(this.url, account);
  }

  update(
    id: number,
    account: Partial<Pick<Account, 'name' | 'number' | 'note'>>,
  ): Observable<void> {
    return this.http.patch<void>(`${this.url}/${id}`, account);
  }

  delete(id: string | number): Observable<null> {
    return this.http.delete<null>(`${this.url}/${id}`);
  }

  searchByName(name: string): Observable<Account[]> {
    return this.http.post<Account[]>(this.url + '/search', { name });
  }
}
