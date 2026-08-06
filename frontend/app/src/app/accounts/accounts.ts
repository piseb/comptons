import { Component, inject } from '@angular/core';
import { AccountsApi } from './accounts-api';
import { rxResource } from '@angular/core/rxjs-interop';
import { Account } from './account';
import { MatTableModule } from '@angular/material/table';
import { MatDialog } from '@angular/material/dialog';
import { AccountForm } from './account-form';
import { MatButtonModule } from '@angular/material/button';
import { MatIconModule } from '@angular/material/icon';

@Component({
  selector: 'app-accounts',
  imports: [MatButtonModule, MatIconModule, MatTableModule],
  templateUrl: './accounts.html',
  styleUrl: './accounts.css',
})
export class Accounts {
  readonly displayedColumns = ['name', 'number', 'note', 'actions'] as const;

  private readonly accountsApi = inject(AccountsApi);

  readonly accounts = rxResource({
    stream: () => this.accountsApi.getAll(),
    defaultValue: [] as Account[],
  });

  private readonly dialog = inject(MatDialog);

  onCreateAccount() {
    this.dialog
      .open(AccountForm)
      .afterClosed()
      .subscribe((created) => {
        if (created) this.accounts.reload();
      });
  }

  onEdit(account: Account) {
    this.dialog
      .open(AccountForm, { data: account })
      .afterClosed()
      .subscribe((updated) => {
        if (updated) this.accounts.reload();
      });
  }

  onDelete(account: Account) {
    const id = account.id;
    this.accountsApi.delete(id).subscribe(() => this.accounts.reload());
  }
}
