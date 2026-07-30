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

  delete(id: string | number): Observable<null> {
    return this.http.delete<null>(`${this.url}/${id}`);
  }

  searchByName(name: string): Observable<Account> {
    return this.http.post<Account>(this.url + '/search', { name });
  }
}
